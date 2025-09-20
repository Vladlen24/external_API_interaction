from dataclasses import dataclass
import time
import requests
import json

url = "https://api.hh.ru/vacancies"

@dataclass
class VacancyData:
    salary: dict
    name: str
    link: str


def retry_request(retries: int):
    def decorator(func):
        def wrapper(*args, **kwargs):
            errors = 0
            while True:
                try:
                    result = func(*args, **kwargs)
                    return result
                except:
                    if errors < retries:
                        errors += 1
                        time.sleep(0.2)
                    else:
                        return None
        return wrapper
    return decorator


@retry_request(retries=5)
def fetch_hh_vacancies(url: str, page: int = 0):
    query_params = {"text": "fastapi",
                    "per_page": 100,
                    "page": page,
                    }
    resp = requests.get(url, query_params)
    if resp.status_code != 200:
        raise Exception("Request failed")
    result = resp.json()
    return result


def fetch_all_hh_vacancies(url: str):
    res0 = fetch_hh_vacancies(url, 7)
    pages = res0['pages']
    
    vacancies = []
    page = 0
    while page < pages and page < 20:
        res = fetch_hh_vacancies(url, page)
        vacancies_per_page = []
        for vacancy_item in res["items"]:
            vacancy = VacancyData(salary=vacancy_item["salary"], name=vacancy_item["name"], link=vacancy_item["url"])
            vacancies_per_page.append(vacancy)
        vacancies.extend(vacancies_per_page)
        page += 1
        print(f"Page {page} was successfully uploaded")
        time.sleep(2)
        
    return vacancies


def main():
    
    vacancies = fetch_all_hh_vacancies(url)
    
    print(vacancies[:5])


if __name__ == "__main__":
    main()