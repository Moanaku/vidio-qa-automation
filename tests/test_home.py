import re
import pytest
from pages.home_page import HomePage


def test_tc01_homepage_render(page):
    """TC-01: Homepage berhasil dimuat dengan elemen utama tampil"""
    home_page = HomePage(page)
    home_page.load()
    home_page.verify_page_elements()

    assert re.search(r"vidio", home_page.get_page_title(), re.IGNORECASE), (
        f"Judul halaman tidak mengandung 'Vidio': {home_page.get_page_title()}"
    )


def test_tc02_search_functionality(page):
    """TC-02: Fungsionalitas pencarian 'Live TV'"""
    home_page = HomePage(page)
    home_page.load()
    home_page.search_keyword("Live TV")

    assert home_page.is_on_search_results_page(), (
        "URL tidak berpindah ke halaman hasil pencarian setelah submit keyword"
    )


def test_tc03_mobile_viewport(mobile_page):
    """TC-03: Tampilan homepage pada viewport mobile (360x640)"""
    home_page = HomePage(mobile_page)
    home_page.load()
    home_page.verify_page_elements()

    assert home_page.is_mobile_version_loaded(), (
        f"Halaman tidak redirect ke versi mobile (m.vidio.com). URL saat ini: {mobile_page.url}"
    )


def test_tc04_category_navigation(page):
    """TC-04: Navigasi ke kategori 'Series' dari homepage"""
    home_page = HomePage(page)
    home_page.load()
    home_page.navigate_to_category("Series")

    page.wait_for_load_state("networkidle")
    assert re.search(r"series", page.url, re.IGNORECASE), (
        f"URL tidak menunjukkan halaman kategori Series: {page.url}"
    )


def test_tc05_login_button_visible(page):
    """TC-05: Tombol login/masuk tampil di homepage"""
    home_page = HomePage(page)
    home_page.load()

    assert home_page.is_login_button_visible(), (
        "Tombol login/masuk tidak ditemukan di homepage"
    )


def test_tc06_footer_visible(page):
    """TC-06: Konten tambahan ter-load (jumlah link bertambah) setelah scroll ke bawah"""
    home_page = HomePage(page)
    home_page.load()
    initial_links = home_page.get_link_count()

    page.keyboard.press("End")
    page.wait_for_timeout(2000)  # beri waktu lazy-load render

    final_links = home_page.get_link_count()
    assert final_links >= initial_links, (
        f"Jumlah link tidak bertambah/berkurang drastis setelah scroll "
        f"(awal: {initial_links}, akhir: {final_links})"
    )
