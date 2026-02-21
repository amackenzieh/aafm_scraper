from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="aafm-scraper",
    version="1.0.0",
    author="Tu Nombre",
    author_email="tu.email@example.com",
    description="Scraper para descargar valores cuota de fondos mutuos desde AAFM (Chile)",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/tu-usuario/aafm_scraper",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Intended Audience :: Financial and Insurance Industry",
        "Topic :: Office/Business :: Financial :: Investment",
    ],
    python_requires=">=3.7",
    install_requires=[
        "requests>=2.28.0",
        "beautifulsoup4>=4.11.0",
        "pandas>=1.5.0",
        "tqdm>=4.64.0",
        "python-dateutil>=2.8.0",
    ],
    keywords="scraper aafm chile fondos mutuos valores cuota",
    project_urls={
        "Bug Reports": "https://github.com/tu-usuario/aafm_scraper/issues",
        "Source": "https://github.com/tu-usuario/aafm_scraper",
    },
)
