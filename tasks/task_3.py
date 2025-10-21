import types
import os
import datetime

def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            result = old_function(*args, **kwargs)
            
            log_entry = f"{current_time} - {old_function.__name__} - args: {args} - kwargs: {kwargs} - result: {result}\n"
            
            with open(path, 'a', encoding='utf-8') as log_file:
                log_file.write(log_entry)
            
            return result
        return new_function
    return __logger

@logger('flat_generator.log')
def flat_generator(list_of_lists):
    for inner_list in list_of_lists:
        for item in inner_list:
            yield item

def test_2():
    # Очистим лог-файл перед началом теста
    if os.path.exists('flat_generator.log'):
        os.remove('flat_generator.log')
    
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)


if __name__ == '__main__':
    test_2()