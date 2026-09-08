import os

from setuptools import Distribution, setup
from wheel.bdist_wheel import bdist_wheel


class BinaryDistribution(Distribution):
    def has_ext_modules(self):
        return True


class PlatformWheel(bdist_wheel):
    """Build a platform wheel for the bundled native shared library."""

    def finalize_options(self):
        super().finalize_options()
        self.root_is_pure = False
        platform = os.environ.get("RKCLAW_WHEEL_PLATFORM")
        if platform:
            self.plat_name = platform

    def get_tag(self):
        _, _, platform = super().get_tag()
        return "py3", "none", platform


setup(
    distclass=BinaryDistribution,
    cmdclass={"bdist_wheel": PlatformWheel},
    zip_safe=False,
)
