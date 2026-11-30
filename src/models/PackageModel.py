"""
pydantic: Python'da veri modeli kurmaya yarayan kütüphane. NovaVision arayüzü bu modellerden oluşuyor.
typing: Bir değişkenin "tipini" söylemeye yarıyor (Literal["a"] = sadece "a" değerini alabilir, Union[A, B] = A ya da B olabilir).
Son satır: SDK'daki hazır temel sınıflar. Bizim bütün sınıflarımız bunlardan türeyecek."""

from pydantic import Field, validator
from typing import List, Optional, Union, Literal
from sdks.novavision.src.base.model import Package, Image, Inputs, Configs, Outputs,Response, Request, Output, Input, Config

#INPUTS-----------------------

class InputImage(Input):
    name: Literal["inputImage"] = "inputImage"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True) #validator: Gelen değere bakıp type alanını otomatik ayarlıyor. Tek görüntüyse "object", listeyse "list"
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "Image"


class InputImageOne(Input):
    name: Literal["inputImageOne"] = "inputImageOne"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "First Image"


class InputImageTwo(Input):
    name: Literal["inputImageTwo"] = "inputImageTwo"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "Second Image"


#OUTPUTS-------------------------


class OutputImage(Output):
    name: Literal["outputImage"] = "outputImage"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "Image"


class OutputScore(Output):
    name: Literal["outputScore"] = "outputScore"
    value: float
    type: Literal["number"] = "number"

    class Config:
        title = "Difference Score"

class OutputEdgeDensity(Output):
    name: Literal["outputEdgeDensity"] = "outputEdgeDensity"
    value: float
    type: Literal["number"] = "number"

    class Config:
        title = "Edge Density (%)"

#EXECUTOR 1: BLUR ----------------------
#1. katman: alanlar

class ConfigGaussianKernel(Config):
    name: Literal["GaussianKernel"] = "GaussianKernel"
    value: int = Field(default=5, ge=1, le=31)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["odd integers between [1, 31]"] = "odd integers between [1, 31]"

    class Config:
        title = "Kernel Size"

class ConfigBorderTypeDefault(Config):
    name: Literal["Default"] = "Default"
    value: Literal["Default"] = "Default"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Default"


class ConfigBorderTypeReflect(Config):
    name: Literal["Reflect"] = "Reflect"
    value: Literal["Reflect"] = "Reflect"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Reflect"


class ConfigBorderTypeReplicate(Config):
    name: Literal["Replicate"] = "Replicate"
    value: Literal["Replicate"] = "Replicate"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Replicate"


class ConfigBorderType(Config):
    name: Literal["BorderType"] = "BorderType"
    value: Union[ConfigBorderTypeDefault, ConfigBorderTypeReflect, ConfigBorderTypeReplicate]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Border Type"

class ConfigMedianKernel(Config):
    name: Literal["MedianKernel"] = "MedianKernel"
    value: int = Field(default=5, ge=1, le=31)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["odd integers between [1, 31]"] = "odd integers between [1, 31]"

    class Config:
        title = "Kernel Size"

class ConfigKeepColorTrue(Config):
    name: Literal["True"] = "True"
    value: Literal[True] = True
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Enable"


class ConfigKeepColorFalse(Config):
    name: Literal["False"] = "False"
    value: Literal[False] = False
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Disable"


class ConfigKeepColor(Config):
    name: Literal["KeepColor"] = "KeepColor"
    value: Union[ConfigKeepColorTrue, ConfigKeepColorFalse]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Keep Color"

#2. katman: seçenekler

class BlurMethodGaussian(Config):
    configGaussianKernel: ConfigGaussianKernel
    configBorderType: ConfigBorderType
    name: Literal["Gaussian"] = "Gaussian"
    value: Literal["Gaussian"] = "Gaussian"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Gaussian Blur"


class BlurMethodMedian(Config):
    configMedianKernel: ConfigMedianKernel
    configKeepColor: ConfigKeepColor
    name: Literal["Median"] = "Median"
    value: Literal["Median"] = "Median"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Median Blur"

#3. katman: dropdown

class ConfigBlurMethod(Config):
    name: Literal["BlurMethod"] = "BlurMethod"
    value: Union[BlurMethodGaussian, BlurMethodMedian]
    type: Literal["object"] = "object"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Blur Method"

#EXECUTOR 2: IMAGE COMPARISON ----------------------
#1. katman: alanlar

class ConfigDiffThreshold(Config):
    name: Literal["DiffThreshold"] = "DiffThreshold"
    value: int = Field(default=30, ge=0, le=255)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["integers between [0, 255]"] = "integers between [0, 255]"

    class Config:
        title = "Threshold"

class ConfigHighlightColorRed(Config):
    name: Literal["Red"] = "Red"
    value: Literal["Red"] = "Red"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Red"


class ConfigHighlightColorGreen(Config):
    name: Literal["Green"] = "Green"
    value: Literal["Green"] = "Green"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Green"


class ConfigHighlightColorBlue(Config):
    name: Literal["Blue"] = "Blue"
    value: Literal["Blue"] = "Blue"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Blue"


class ConfigHighlightColor(Config):
    name: Literal["HighlightColor"] = "HighlightColor"
    value: Union[ConfigHighlightColorRed, ConfigHighlightColorGreen, ConfigHighlightColorBlue]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Highlight Color"

class ConfigDiffScale(Config): #Fark haritası soluk çıkarsa bu sayıyla çarpılıp daha görünür hâle getirilir.
    name: Literal["DiffScale"] = "DiffScale"
    value: float = Field(default=1.0, ge=0.1, le=10.0)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["decimals between [0.1, 10.0]"] = "decimals between [0.1, 10.0]"

    class Config:
        title = "Scale"

class ConfigNormalizeTrue(Config):
    name: Literal["True"] = "True"
    value: Literal[True] = True
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Enable"


class ConfigNormalizeFalse(Config):
    name: Literal["False"] = "False"
    value: Literal[False] = False
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Disable"


class ConfigNormalize(Config):
    name: Literal["Normalize"] = "Normalize"
    value: Union[ConfigNormalizeTrue, ConfigNormalizeFalse]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Normalize Output"

#2. katman: seçenekler

class DiffMethodAbsolute(Config):
    configDiffThreshold: ConfigDiffThreshold
    configHighlightColor: ConfigHighlightColor
    name: Literal["Absolute"] = "Absolute"
    value: Literal["Absolute"] = "Absolute"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Absolute Difference"


class DiffMethodSquared(Config):
    configDiffScale: ConfigDiffScale
    configNormalize: ConfigNormalize
    name: Literal["Squared"] = "Squared"
    value: Literal["Squared"] = "Squared"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Squared Difference"

#3. katman: dropdown

class ConfigDiffMethod(Config):
    name: Literal["DiffMethod"] = "DiffMethod"
    value: Union[DiffMethodAbsolute, DiffMethodSquared]
    type: Literal["object"] = "object"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Difference Method"

#EXECUTOR 3: RESIZE ----------------------
#1. katman: alanlar

class ConfigScaleFactor(Config):
    name: Literal["ScaleFactor"] = "ScaleFactor"
    value: float = Field(default=0.5, ge=0.1, le=5.0)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["decimals between [0.1, 5.0]"] = "decimals between [0.1, 5.0]"

    class Config:
        title = "Scale Factor"

class ConfigInterpolationLinear(Config):
    name: Literal["Linear"] = "Linear"
    value: Literal["Linear"] = "Linear"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Linear"


class ConfigInterpolationNearest(Config):
    name: Literal["Nearest"] = "Nearest"
    value: Literal["Nearest"] = "Nearest"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Nearest"


class ConfigInterpolationCubic(Config):
    name: Literal["Cubic"] = "Cubic"
    value: Literal["Cubic"] = "Cubic"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Cubic"


class ConfigInterpolationArea(Config):
    name: Literal["Area"] = "Area"
    value: Literal["Area"] = "Area"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Area"


class ConfigInterpolation(Config):
    name: Literal["Interpolation"] = "Interpolation"
    value: Union[ConfigInterpolationLinear, ConfigInterpolationNearest, ConfigInterpolationCubic, ConfigInterpolationArea]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Interpolation"

class ConfigResizeWidth(Config):
    name: Literal["ResizeWidth"] = "ResizeWidth"
    value: int = Field(default=640, ge=1, le=4096)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["integers between [1, 4096]"] = "integers between [1, 4096]"

    class Config:
        title = "Width (px)"

class ConfigKeepAspectRatioTrue(Config):
    name: Literal["True"] = "True"
    value: Literal[True] = True
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Enable"


class ConfigKeepAspectRatioFalse(Config):
    name: Literal["False"] = "False"
    value: Literal[False] = False
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Disable"


class ConfigKeepAspectRatio(Config):
    name: Literal["KeepAspectRatio"] = "KeepAspectRatio"
    value: Union[ConfigKeepAspectRatioTrue, ConfigKeepAspectRatioFalse]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Keep Aspect Ratio"

#2. katman: seçenekler

class ResizeMethodScale(Config):
    configScaleFactor: ConfigScaleFactor
    configInterpolation: ConfigInterpolation
    name: Literal["Scale"] = "Scale"
    value: Literal["Scale"] = "Scale"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Scale by Factor"


class ResizeMethodFixed(Config):
    configResizeWidth: ConfigResizeWidth
    configKeepAspectRatio: ConfigKeepAspectRatio
    name: Literal["Fixed"] = "Fixed"
    value: Literal["Fixed"] = "Fixed"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Fixed Width"

#3. katman: dropdown

class ConfigResizeMethod(Config):
    name: Literal["ResizeMethod"] = "ResizeMethod"
    value: Union[ResizeMethodScale, ResizeMethodFixed]
    type: Literal["object"] = "object"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Resize Method"

#EXECUTOR 4: EDGE DETECTION ----------------------
#1. katman: alanlar

class ConfigCannyLowThreshold(Config):
    name: Literal["CannyLowThreshold"] = "CannyLowThreshold"
    value: int = Field(default=50, ge=0, le=255)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["integers between [0, 255]"] = "integers between [0, 255]"

    class Config:
        title = "Low Threshold"


class ConfigL2GradientFalse(Config):
    name: Literal["False"] = "False"
    value: Literal[False] = False
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Disable"


class ConfigL2GradientTrue(Config):
    name: Literal["True"] = "True"
    value: Literal[True] = True
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Enable"


class ConfigL2Gradient(Config):
    name: Literal["L2Gradient"] = "L2Gradient"
    value: Union[ConfigL2GradientFalse, ConfigL2GradientTrue]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "L2 Gradient"


class ConfigSobelKernel(Config):
    name: Literal["SobelKernel"] = "SobelKernel"
    value: int = Field(default=3, ge=1, le=7)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["odd integers between [1, 7]"] = "odd integers between [1, 7]"

    class Config:
        title = "Kernel Size"


class ConfigSobelDirectionBoth(Config):
    name: Literal["Both"] = "Both"
    value: Literal["Both"] = "Both"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Both"


class ConfigSobelDirectionX(Config):
    name: Literal["X"] = "X"
    value: Literal["X"] = "X"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "X"


class ConfigSobelDirectionY(Config):
    name: Literal["Y"] = "Y"
    value: Literal["Y"] = "Y"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Y"


class ConfigSobelDirection(Config):
    name: Literal["SobelDirection"] = "SobelDirection"
    value: Union[ConfigSobelDirectionBoth, ConfigSobelDirectionX, ConfigSobelDirectionY]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Direction"


#2. katman: seçenekler

class EdgeMethodCanny(Config):
    configCannyLowThreshold: ConfigCannyLowThreshold
    configL2Gradient: ConfigL2Gradient
    name: Literal["Canny"] = "Canny"
    value: Literal["Canny"] = "Canny"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Canny"


class EdgeMethodSobel(Config):
    configSobelKernel: ConfigSobelKernel
    configSobelDirection: ConfigSobelDirection
    name: Literal["Sobel"] = "Sobel"
    value: Literal["Sobel"] = "Sobel"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Sobel"


#3. katman: dropdown

class ConfigEdgeMethod(Config):
    name: Literal["EdgeMethod"] = "EdgeMethod"
    value: Union[EdgeMethodCanny, EdgeMethodSobel]
    type: Literal["object"] = "object"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Edge Method"

#EXECUTOR PAKETLEME ----------------------
#Executor 1: Blur

class BlurInputs(Inputs):
    inputImage: InputImage


class BlurConfigs(Configs):
    configBlurMethod: ConfigBlurMethod


class BlurOutputs(Outputs):
    outputImage: OutputImage


class BlurRequest(Request):
    inputs: Optional[BlurInputs]
    configs: BlurConfigs

    class Config:
        json_schema_extra = {
            "target": "configs"
        }


class BlurResponse(Response):
    outputs: BlurOutputs


class BlurExecutor(Config):
    name: Literal["Blur"] = "Blur"
    value: Union[BlurRequest, BlurResponse]
    type: Literal["object"] = "object"
    field: Literal["option"] = "option"

    class Config:
        title = "Blur"
        json_schema_extra = {
            "target": {
                "value": 0
            }
        }

#Executor 2: ImageComparison

class ImageComparisonInputs(Inputs):
    inputImageOne: InputImageOne
    inputImageTwo: InputImageTwo


class ImageComparisonConfigs(Configs):
    configDiffMethod: ConfigDiffMethod


class ImageComparisonOutputs(Outputs):
    outputImage: OutputImage
    outputScore: OutputScore


class ImageComparisonRequest(Request):
    inputs: Optional[ImageComparisonInputs]
    configs: ImageComparisonConfigs

    class Config:
        json_schema_extra = {
            "target": "configs"
        }


class ImageComparisonResponse(Response):
    outputs: ImageComparisonOutputs


class ImageComparisonExecutor(Config):
    name: Literal["ImageComparison"] = "ImageComparison"
    value: Union[ImageComparisonRequest, ImageComparisonResponse]
    type: Literal["object"] = "object"
    field: Literal["option"] = "option"

    class Config:
        title = "Image Comparison"
        json_schema_extra = {
            "target": {
                "value": 0
            }
        }


#Executor 3: Resize

class ResizeInputs(Inputs):
    inputImage: InputImage


class ResizeConfigs(Configs):
    configResizeMethod: ConfigResizeMethod


class ResizeOutputs(Outputs):
    outputImage: OutputImage


class ResizeRequest(Request):
    inputs: Optional[ResizeInputs]
    configs: ResizeConfigs

    class Config:
        json_schema_extra = {
            "target": "configs"
        }


class ResizeResponse(Response):
    outputs: ResizeOutputs


class ResizeExecutor(Config):
    name: Literal["Resize"] = "Resize"
    value: Union[ResizeRequest, ResizeResponse]
    type: Literal["object"] = "object"
    field: Literal["option"] = "option"

    class Config:
        title = "Resize"
        json_schema_extra = {
            "target": {
                "value": 0
            }
        }

#Executor 4: EdgeDetection

class EdgeDetectionInputs(Inputs):
    inputImage: InputImage


class EdgeDetectionConfigs(Configs):
    configEdgeMethod: ConfigEdgeMethod


class EdgeDetectionOutputs(Outputs):
    outputImage: OutputImage
    outputEdgeDensity: OutputEdgeDensity


class EdgeDetectionRequest(Request):
    inputs: Optional[EdgeDetectionInputs]
    configs: EdgeDetectionConfigs

    class Config:
        json_schema_extra = {
            "target": "configs"
        }


class EdgeDetectionResponse(Response):
    outputs: EdgeDetectionOutputs


class EdgeDetectionExecutor(Config):
    name: Literal["EdgeDetection"] = "EdgeDetection"
    value: Union[EdgeDetectionRequest, EdgeDetectionResponse]
    type: Literal["object"] = "object"
    field: Literal["option"] = "option"

    class Config:
        title = "Edge Detection"
        json_schema_extra = {
            "target": {
                "value": 0
            }
        }

#PAKET SEVİYESİ ----------------------

class ConfigExecutor(Config):
    name: Literal["ConfigExecutor"] = "ConfigExecutor"
    value: Union[BlurExecutor, ImageComparisonExecutor, ResizeExecutor, EdgeDetectionExecutor]
    type: Literal["executor"] = "executor"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Task"
        json_schema_extra = {
            "target": "value"
        }


class PackageConfigs(Configs):
    executor: ConfigExecutor


class PackageModel(Package):
    configs: PackageConfigs
    type: Literal["component"] = "component"
    name: Literal["ImageToolkit"] = "ImageToolkit"