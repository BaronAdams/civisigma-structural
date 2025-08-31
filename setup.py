from setuptools import setup, find_packages

setup(
    name="artworks",
    version="0.1",
    packages=find_packages(include=["artworks*"]),  # Force l'inclusion du package
    package_dir={"": "."},                          # Cherche le package à la racine
)