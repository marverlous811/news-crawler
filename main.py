from src.news import run_crawler

keywords = []

if __name__ == "__main__":
    run_crawler("vnexpress", "phap-luat", keywords, "01/01/2024", "31/12/2024", "./data")
    run_crawler("tuoitre", "phap-luat", keywords, "01/01/2024", "31/12/2024", "./data")
    run_crawler("vnexpress", "phap-luat", keywords, "01/01/2024", "31/12/2024", "./data")
    run_crawler("tuoitre", "phap-luat", keywords, "01/01/2024", "31/12/2024", "./data")