import os
from setuptools import setup, find_packages

ROOT = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
    long_description = f.read()

with open(os.path.join(ROOT, "requirements.txt"), encoding="utf-8") as f:
    install_requires = [
        line.strip() for line in f
        if line.strip() and not line.strip().startswith("#")
    ]

setup(
    name="exopipe",
    version="1.0.0",
    description="AI-enabled detection & classification of exoplanet transits from noisy TESS light curves",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(include=["exopipe", "exopipe.*"]),
    install_requires=install_requires,
    python_requires=">=3.9",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Astronomy",
    ],
)
