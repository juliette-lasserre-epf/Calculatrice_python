import unittest
from operation import add, sous, mult, div

class test_op(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(add(3, 2), 5)
    def test_soustaction(self):
            self.assertEqual(sous(3, 2), 1)
    def test_multiplication(self):
            self.assertEqual(mult(3, 2), 6) 
    def test_division(self):
            self.assertEqual(div(10, 2), 5)

    def test_div_zero(self):
                self.assertEqual(div(10, 0), "Erreur, division par zero impossible")

if __name__=="__main__":
       unittest.main()
