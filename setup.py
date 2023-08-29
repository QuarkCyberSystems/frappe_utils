from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in frappe_utils/__init__.py
from frappe_utils import __version__ as version

setup(
	name="frappe_utils",
	version=version,
	description="utility tools and more around frappe framework",
	author="Prafful Suthar",
	author_email="prafful@castlecraft.in",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
