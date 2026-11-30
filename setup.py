import setuptools

setuptools.setup(
    name="pre-image-toolkit",
    version="0.0.1",
    author="Sena Oz",
    description="NovaVision ImageToolkit: Blur, ImageComparison, Resize and EdgeDetection executors",
    url="https://github.com/SENA-o7/pre-image-toolkit",
    license="MIT",
    install_requires=["sdk", "opencv-python-headless", "numpy"],

    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],

    packages=[
        "novavision.image_toolkit",
        "novavision.image_toolkit.executors",
        "novavision.image_toolkit.models",
        "novavision.image_toolkit.utils",
    ],
    package_dir={"novavision.image_toolkit": "src"},
    python_requires=">=3.6",
)