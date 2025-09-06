from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="robot-framework-web",
    version="2.0.0",
    author="Robot Framework Web Team",
    author_email="team@robotframework-web.com",
    description="A modern Robot Framework web testing framework",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/robot-framework-web",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Testing",
        "Topic :: Software Development :: Quality Assurance",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "black>=23.11.0",
            "flake8>=6.1.0",
            "pre-commit>=3.5.0",
        ],
        "reporting": [
            "robotframework-reportportal>=5.4.1",
            "robotframework-allure-robotframework>=2.13.2",
        ],
        "playwright": [
            "robotframework-playwright>=17.5.0",
            "playwright>=1.40.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "rfweb=libraries.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.robot", "*.yaml", "*.json", "*.md"],
    },
)