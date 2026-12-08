"""
main
"""

import pylogconf.core
from pytconf import config_arg_parse_and_launch, get_free_args, register_endpoint, register_main

from pysvgview.static import APP_NAME, DESCRIPTION, VERSION_STR
from pysvgview.svg_view import view_svgs


@register_endpoint(
    allow_free_args=True,
    description="View svgs",
)
def view() -> None:
    view_svgs(get_free_args())


@register_main(
    main_description=DESCRIPTION,
    app_name=APP_NAME,
    version=VERSION_STR,
)
def main() -> None:
    pylogconf.core.setup()
    config_arg_parse_and_launch()


if __name__ == "__main__":
    main()
