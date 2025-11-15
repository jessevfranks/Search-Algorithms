import unittest

from jesse_franks_q3 import *


class MyTestCase(unittest.TestCase):
    def test_part_3_valid(self):
        grid = [[False, False, False],
                [False, True, False],
                [False, False, False]]
        print(find_shortest_path((0,0), (2,1), grid))

    def test_part_3_invalid(self):
        grid = [[False, True, False],
                [False, True, False],
                [False, True, False]]

        print(find_shortest_path((0, 0), (0, 2), grid))



if __name__ == '__main__':
    unittest.main()
