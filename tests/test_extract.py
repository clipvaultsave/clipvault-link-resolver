import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from clipvault_link_resolver.cli import extract_urls

def test_share_text():
    assert extract_urls("看看 https://v.douyin.com/abc/ 好") == ["https://v.douyin.com/abc/"]
    assert extract_urls("no link") == []
    assert extract_urls("https://a.com/1, https://a.com/1") == ["https://a.com/1"]

if __name__ == "__main__":
    test_share_text(); print("ok")
