import os
from urllib.request import urlopen

import pytest
from htmlbook.book_name import get_project_name
from htmlbook.http_retry import retry_http


# MIT quarantines some GitHub-hosted runner addresses, so this live check
# times out at random on CI. Skip it there until this issue is resolved:
# https://github.com/RussTedrake/manipulation/issues/633
@pytest.mark.skipif(
    os.environ.get("GITHUB_ACTIONS") == "true",
    reason="MIT blocks some GitHub runner IPs; see https://github.com/RussTedrake/manipulation/issues/633",
)
def test_website_up() -> None:
    url = f"https://{get_project_name()}.mit.edu/python/index.html"

    def check():
        with urlopen(url, timeout=30) as response:
            assert (
                response.status == 200
            ), f"Website {url} returned status code {response.status}"

    retry_http(check)
