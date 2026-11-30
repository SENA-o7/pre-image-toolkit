import os
import cv2
import sys
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), '../../../../'))

from sdks.novavision.src.media.image import Image
from sdks.novavision.src.base.component import Component
from sdks.novavision.src.helper.executor import Executor
from components.ImageToolkit.src.utils.response import build_response_comparison
from components.ImageToolkit.src.models.PackageModel import PackageModel


class ImageComparison(Component):
    def __init__(self, request, bootstrap):
        super().__init__(request, bootstrap)
        self.request.model = PackageModel(**(self.request.data))
        self.method = self.request.get_param("DiffMethod")
        self.image_one = self.request.get_param("inputImageOne")
        self.image_two = self.request.get_param("inputImageTwo")
        self.score = 0.0
        self.load_parameters()

    def load_parameters(self):
        if self.method == "Absolute":
            self.threshold = self.request.get_param("DiffThreshold")
            self.color = self.request.get_param("HighlightColor")
        elif self.method == "Squared":
            self.scale = self.request.get_param("DiffScale")
            self.normalize = self.request.get_param("Normalize")

    @staticmethod
    def bootstrap(config: dict) -> dict:
        return {}

    @staticmethod
    def to_bgr(image):
        image = np.asarray(image).astype(np.uint8)
        if len(image.shape) == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        return image

    def compare(self, img_a, img_b):
        img_a = self.to_bgr(img_a)
        img_b = self.to_bgr(img_b)
        if img_a.shape[:2] != img_b.shape[:2]:
            img_b = cv2.resize(img_b, (img_a.shape[1], img_a.shape[0]))

        if self.method == "Absolute":
            diff = cv2.absdiff(img_a, img_b)
            gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
            _, mask = cv2.threshold(gray, int(self.threshold), 255, cv2.THRESH_BINARY)
            colors = {"Red": (0, 0, 255), "Green": (0, 255, 0), "Blue": (255, 0, 0)}
            result = img_a.copy()
            result[mask > 0] = colors[self.color]
            self.score = round(float(np.count_nonzero(mask)) / mask.size * 100, 2)
            return result

        elif self.method == "Squared":
            sq = (img_a.astype(np.float32) - img_b.astype(np.float32)) ** 2
            self.score = round(float(sq.mean()), 2)
            sq = sq * float(self.scale)
            if str(self.normalize) == "True":
                sq = cv2.normalize(sq, None, 0, 255, cv2.NORM_MINMAX)
            return np.clip(sq, 0, 255).astype(np.uint8)

    def run(self):
        img_one = Image.get_frame(img=self.image_one, redis_db=self.redis_db)
        img_two = Image.get_frame(img=self.image_two, redis_db=self.redis_db)
        img_one.value = self.compare(img_one.value, img_two.value)
        self.image = Image.set_frame(img=img_one, package_uID=self.uID, redis_db=self.redis_db)
        packageModel = build_response_comparison(context=self)
        return packageModel


if "__main__" == __name__:
    Executor(sys.argv[1]).run()