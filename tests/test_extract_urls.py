from app.extract_urls import extract_urls


def test_extract_unique_urls_deduplicate_and_sort():
    messages = [
        "Hello https://example.com and http://test.com",
        "Again https://example.com",
        "No links here, but check Realtor.com",
        "",
    ]

    urls = extract_urls(messages=messages)

    assert urls == [
        "http://test.com",
        "https://Realtor.com",
        "https://example.com",
    ]
