import os
import cv2
import sys
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), '../../../../'))

from sdks.novavision.src.media.image import Image
from sdks.novavision.src.base.component import Component
from sdks.novavision.src.helper.executor import Executor
from components.ImageToolkit.src.utils.response import build_response_edge
from components.ImageToolkit.src.models.PackageModel import PackageModel


class EdgeDetection(Component):
    def __init__(self, request, bootstrap):
        super().__init__(request, bootstrap)
        self.request.model = PackageModel(**(self.request.data))
        self.method = self.request.get_param("EdgeMethod")
        self.images = self.request.get_param("inputImage")
        self.density = 0.0
        self.load_parameters()

    def load_parameters(self):
        if self.method == "Canny":
            self.low = self.request.get_param("CannyLowThreshold")
            self.l2 = self.request.get_param("L2Gradient")
        elif self.method == "Sobel":
            self.kernel = self.request.get_param("SobelKernel")
            self.direction = self.request.get_param("SobelDirection")

    @staticmethod
    def bootstrap(config: dict) -> dict:
        return {}

    @staticmethod
    def make_odd(k):
        k = int(k)
        return k if k % 2 == 1 else k + 1

    def detect_edges(self, image):
        image = np.asarray(image).astype(np.uint8)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image

        if self.method == "Canny":
            low = int(self.low)
            high = min(low * 3, 255)
            edges = cv2.Canny(gray, low, high, L2gradient=(str(self.l2) == "True"))
            edge_mask = edges > 0

        elif self.method == "Sobel":
            k = self.make_odd(self.kernel)
            gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=k)
            gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=k)
            if self.direction == "X":
                magnitude = np.abs(gx)
            elif self.direction == "Y":
                magnitude = np.abs(gy)
            else:
                magnitude = cv2.magnitude(gx, gy)
            edges = cv2.convertScaleAbs(magnitude)
            edge_mask = edges > 50

        self.density = round(float(np.count_nonzero(edge_mask)) / edge_mask.size * 100, 2)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    def run(self):
        img = Image.get_frame(img=self.images, redis_db=self.redis_db)
        img.value = self.detect_edges(img.value)
        self.image = Image.set_frame(img=img, package_uID=self.uID, redis_db=self.redis_db)
        packageModel = build_response_edge(context=self)
        return packageModel


if "__main__" == __name__:
    Executor(sys.argv[1]).run()