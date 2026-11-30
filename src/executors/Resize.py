import os
import cv2
import sys
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), '../../../../'))

from sdks.novavision.src.media.image import Image
from sdks.novavision.src.base.component import Component
from sdks.novavision.src.helper.executor import Executor
from components.ImageToolkit.src.utils.response import build_response_resize
from components.ImageToolkit.src.models.PackageModel import PackageModel


class Resize(Component):
    def __init__(self, request, bootstrap):
        super().__init__(request, bootstrap)
        self.request.model = PackageModel(**(self.request.data))
        self.method = self.request.get_param("ResizeMethod")
        self.images = self.request.get_param("inputImage")
        self.load_parameters()

    def load_parameters(self):
        if self.method == "Scale":
            self.scale_factor = self.request.get_param("ScaleFactor")
            self.interpolation = self.request.get_param("Interpolation")
        elif self.method == "Fixed":
            self.width = self.request.get_param("ResizeWidth")
            self.keep_aspect = self.request.get_param("KeepAspectRatio")

    @staticmethod
    def bootstrap(config: dict) -> dict:
        return {}

    def resize(self, image):
        image = np.asarray(image).astype(np.uint8)
        h, w = image.shape[:2]

        if self.method == "Scale":
            methods = {
                "Linear": cv2.INTER_LINEAR,
                "Nearest": cv2.INTER_NEAREST,
                "Cubic": cv2.INTER_CUBIC,
                "Area": cv2.INTER_AREA,
            }
            f = float(self.scale_factor)
            return cv2.resize(image, None, fx=f, fy=f, interpolation=methods[self.interpolation])

        elif self.method == "Fixed":
            new_w = int(self.width)
            if str(self.keep_aspect) == "True":
                new_h = max(1, round(h * new_w / w))
            else:
                new_h = h
            interp = cv2.INTER_AREA if new_w < w else cv2.INTER_LINEAR
            return cv2.resize(image, (new_w, new_h), interpolation=interp)

    def run(self):
        img = Image.get_frame(img=self.images, redis_db=self.redis_db)
        img.value = self.resize(img.value)
        self.image = Image.set_frame(img=img, package_uID=self.uID, redis_db=self.redis_db)
        packageModel = build_response_resize(context=self)
        return packageModel


if "__main__" == __name__:
    Executor(sys.argv[1]).run()