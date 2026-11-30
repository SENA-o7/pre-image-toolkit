from sdks.novavision.src.helper.package import PackageHelper
from components.ImageToolkit.src.models.PackageModel import (
    PackageModel, PackageConfigs, ConfigExecutor,
    OutputImage, OutputScore, OutputEdgeDensity,
    BlurExecutor, BlurResponse, BlurOutputs,
    ImageComparisonExecutor, ImageComparisonResponse, ImageComparisonOutputs,
    ResizeExecutor, ResizeResponse, ResizeOutputs,
    EdgeDetectionExecutor, EdgeDetectionResponse, EdgeDetectionOutputs,
)

def build_response_blur(context):
    outputImage = OutputImage(value=context.image)
    outputs = BlurOutputs(outputImage=outputImage)
    response = BlurResponse(outputs=outputs)
    blurExecutor = BlurExecutor(value=response)
    executor = ConfigExecutor(value=blurExecutor)
    packageConfigs = PackageConfigs(executor=executor)
    package = PackageHelper(packageModel=PackageModel, packageConfigs=packageConfigs)
    packageModel = package.build_model(context)
    return packageModel

def build_response_comparison(context):
    outputImage = OutputImage(value=context.image)
    outputScore = OutputScore(value=context.score)
    outputs = ImageComparisonOutputs(outputImage=outputImage, outputScore=outputScore)
    response = ImageComparisonResponse(outputs=outputs)
    comparisonExecutor = ImageComparisonExecutor(value=response)
    executor = ConfigExecutor(value=comparisonExecutor)
    packageConfigs = PackageConfigs(executor=executor)
    package = PackageHelper(packageModel=PackageModel, packageConfigs=packageConfigs)
    packageModel = package.build_model(context)
    return packageModel

def build_response_comparison(context):
    outputImage = OutputImage(value=context.image)
    outputScore = OutputScore(value=context.score)
    outputs = ImageComparisonOutputs(outputImage=outputImage, outputScore=outputScore)
    response = ImageComparisonResponse(outputs=outputs)
    comparisonExecutor = ImageComparisonExecutor(value=response)
    executor = ConfigExecutor(value=comparisonExecutor)
    packageConfigs = PackageConfigs(executor=executor)
    package = PackageHelper(packageModel=PackageModel, packageConfigs=packageConfigs)
    packageModel = package.build_model(context)
    return packageModel

def build_response_edge(context):
    outputImage = OutputImage(value=context.image)
    outputEdgeDensity = OutputEdgeDensity(value=context.density)
    outputs = EdgeDetectionOutputs(outputImage=outputImage, outputEdgeDensity=outputEdgeDensity)
    response = EdgeDetectionResponse(outputs=outputs)
    edgeExecutor = EdgeDetectionExecutor(value=response)
    executor = ConfigExecutor(value=edgeExecutor)
    packageConfigs = PackageConfigs(executor=executor)
    package = PackageHelper(packageModel=PackageModel, packageConfigs=packageConfigs)
    packageModel = package.build_model(context)
    return packageModel