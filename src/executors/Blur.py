import os
import cv2
import sys
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), '../../../../'))

from sdks.novavision.src.media.image import Image
from sdks.novavision.src.base.component import Component
from sdks.novavision.src.helper.executor import Executor
from components.ImageToolkit.src.utils.response import build_response_blur
from components.ImageToolkit.src.models.PackageModel import PackageModel

class Blur(Component):
    def __init__(self, request, bootstrap):
        super().__init__(request, bootstrap)
        self.request.model = PackageModel(**(self.request.data))
        self.method = self.request.get_param("BlurMethod")
        self.images = self.request.get_param("inputImage")
        self.load_parameters()

    def load_parameters(self):
        if self.method == "Gaussian":
            self.kernel = self.request.get_param("GaussianKernel")
            self.border_type = self.request.get_param("BorderType")
        elif self.method == "Median":
            self.kernel = self.request.get_param("MedianKernel")
            self.keep_color = self.request.get_param("KeepColor")

    @staticmethod
    def bootstrap(config: dict) -> dict:
        return {}

    @staticmethod
    def make_odd(k):
        k = int(k)
        return k if k % 2 == 1 else k + 1