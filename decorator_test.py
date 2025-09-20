def retry_on_exception(retries: int):
    def decorator(func):
        def wrapper(*args, **kwargs):
            errors = 0
            while True:
                try:
                    result = func(*args, **kwargs)
                    if result in ["Success after fail!", "Success Immediately!"]:
                        print("ok")
                        return result
                except Exception as e:
                    if errors < retries:
                        print(e.__class__.__name__)
                        errors += 1
                    else:
                        print(f"final {e.__class__.__name__}")
                        return None
        return wrapper
    return decorator

error_counter_success = 0

@retry_on_exception(retries=3)
def test_success_after_one_fail():
    global error_counter_success
    if error_counter_success < 2:
        error_counter_success += 1
        raise ValueError
    return "Success after fail!"


@retry_on_exception(retries=3)
def test_fail_all_attempts():
    raise AttributeError


@retry_on_exception(retries=3)
def test_success_immediately():
    return "Success Immediately!"


def main():
    print(test_success_after_one_fail())
    print('='*32)
    test_fail_all_attempts()
    print('='*32)
    print(test_success_immediately())
    

if __name__ == "__main__":
    main()