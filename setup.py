from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in quality_asia_erp/__init__.py
from quality_asia_erp import __version__ as version

setup(
	name="quality_asia_erp",
	version=version,
	description="Quality Asia ERP",
	author="Akshay Sharma",
	author_email="akshaysharma@nestorbird.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
