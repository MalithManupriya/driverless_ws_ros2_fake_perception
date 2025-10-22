from setuptools import find_packages
from setuptools import setup

setup(
    name='fake_perception',
    version='0.0.1',
    packages=find_packages(
        include=('fake_perception', 'fake_perception.*')),
)
