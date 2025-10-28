from unittest import TestCase
from framework import AssemblyTest, print_coverage
import subprocess


class TestAbs(TestCase):
    def test_zero(self):
        t = AssemblyTest(self, "abs.s")
        # load 0 into register a0
        t.input_scalar("a0", 0)
        # call the abs function
        t.call("abs")
        # check that after calling abs, a0 is equal to 0 (abs(0) = 0)
        t.check_scalar("a0", 0)
        # generate the `assembly/TestAbs_test_zero.s` file and run it through venus
        t.execute()

    def test_one(self):
        # same as test_zero, but with input 1
        t = AssemblyTest(self, "abs.s")
        t.input_scalar("a0", 1)
        t.call("abs")
        t.check_scalar("a0", 1)
        t.execute()

    def test_minus_one(self):
        t = AssemblyTest(self, "abs.s")
        t.input_scalar("a0", -1)
        t.call("abs")
        t.check_scalar("a0", 1)
        t.execute()

    @classmethod
    def tearDownClass(cls):
        print_coverage("abs.s", verbose=False)


class TestRelu(TestCase):
    def test_simple(self):
        t = AssemblyTest(self, "relu.s")
        # create an array in the data section
        array0 = t.array([1, -2, 3, -4, 5, -6, 7, -8, 9])
        # load address of `array0` into register a0
        t.input_array("a0", array0)
        # set a1 to the length of our array
        t.input_scalar("a1", len(array0))
        # call the relu function
        t.call("relu")
        # check that the array0 was changed appropriately
        t.check_array(array0, [1, 0, 3, 0, 5, 0, 7, 0, 9])
        # generate the `assembly/TestRelu_test_simple.s` file and run it through venus
        t.execute()

    def test_zero_length(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([])
        t.input_array("a0", array0)
        t.input_scalar("a1", 0)
        t.call("relu")
        t.execute(code=78)

    def test_negative_length(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([2, 3])
        t.input_array("a0", array0)
        t.input_scalar("a1", -255)
        t.call("relu")
        t.execute(code=78)

    def test_single_element_positive(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([255])
        t.input_array("a0", array0)
        t.input_scalar("a1", 1)
        t.call("relu")
        t.check_array(array0, [255])
        t.execute()

    def test_single_element_negative(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([-255])
        t.input_array("a0", array0)
        t.input_scalar("a1", 1)
        t.call("relu")
        t.check_array(array0, [0])
        t.execute()

    def test_single_element_zero(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([0])
        t.input_array("a0", array0)
        t.input_scalar("a1", 1)
        t.call("relu")
        t.check_array(array0, [0])
        t.execute()
    
    def test_all_zero_element(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([0, 0, 0, 0, 0, 0])
        t.input_array("a0", array0)
        t.input_scalar("a1", 6)
        t.call("relu")
        t.check_array(array0, [0, 0, 0, 0, 0, 0])
        t.execute()
    
    def test_all_negateive_element(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([-2, -1, -5, -4, -3, -6])
        t.input_array("a0", array0)
        t.input_scalar("a1", 6)
        t.call("relu")
        t.check_array(array0, [0, 0, 0, 0, 0, 0])
        t.execute()

    def test_all_positive_element(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([7, 6, 5, 4, 1, 2, 3])
        t.input_array("a0", array0)
        t.input_scalar("a1", 7)
        t.call("relu")
        t.check_array(array0, [7, 6, 5, 4, 1, 2, 3])
        t.execute()

    def test_mixed_array(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([7, -6, 5, -4, 0, 1, -2, 3])
        t.input_array("a0", array0)
        t.input_scalar("a1", 8)
        t.call("relu")
        t.check_array(array0, [7, 0, 5, 0, 0, 1, 0, 3])
        t.execute()

    def test_boundary_values(self):
        t = AssemblyTest(self, "relu.s")
        array0 = t.array([2**31 - 1, -2**31, 0])
        t.input_array("a0", array0)
        t.input_scalar("a1", 3)
        t.call("relu")
        t.check_array(array0, [2**31 - 1, 0, 0])
        t.execute()


    @classmethod
    def tearDownClass(cls):
        print_coverage("relu.s", verbose=False)


class TestArgmax(TestCase):
    def test_simple(self):
        t = AssemblyTest(self, "argmax.s")
        # create an array in the data section
        array0 = t.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        # load address of the array into register a0
        t.input_array("a0", array0)
        # set a1 to the length of the array
        t.input_scalar("a1", len(array0))
        # call the `argmax` function
        t.call("argmax")
        # check that the register a0 contains the correct output
        t.check_scalar("a0", 8)
        # generate the `assembly/TestArgmax_test_simple.s` file and run it through venus
        t.execute()
    

    def test_zero_length(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([])
        t.input_array("a0", array0)
        t.input_scalar("a1", 0)
        t.call("argmax")
        t.execute(code=77)

    def test_negative_length(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([])
        t.input_array("a0", array0)
        t.input_scalar("a1", -255)
        t.call("argmax")
        t.execute(code=77)

    def test_single_element(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([255])
        t.input_array("a0", array0)
        t.input_scalar("a1", 1)
        t.call("argmax")
        t.check_scalar("a0", 0)
        t.execute()

    def test_all_same_element(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([1, 1, 1, 1, 1, 1])
        t.input_array("a0", array0)
        t.input_scalar("a1", 6)
        t.call("argmax")
        t.check_scalar("a0", 0)
        t.execute()

    def test_one_largest_element(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([1, 2, 4, 2, 1])
        t.input_array("a0", array0)
        t.input_scalar("a1", 5)
        t.call("argmax")
        t.check_scalar("a0", 2)
        t.execute()

    def test_muliti_largest_element(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([1, 2, 3, 3, 2, 1])
        t.input_array("a0", array0)
        t.input_scalar("a1", 6)
        t.call("argmax")
        t.check_scalar("a0", 2)
        t.execute()

    def test_boundary_values(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([2**31 - 1, -2**31, 0])
        t.input_array("a0", array0)
        t.input_scalar("a1", 3)
        t.call("argmax")
        t.check_scalar("a0", 0)
        t.execute()
    
    def test_largest_index_zero(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([0, -1, -2, -3, -4])
        t.input_array("a0", array0)
        t.input_scalar("a1", 5)
        t.call("argmax")
        t.check_scalar("a0", 0)
        t.execute()
    
    def test_largest_index_last(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([-1, -2, -3, -4, 0])
        t.input_array("a0", array0)
        t.input_scalar("a1", 5)
        t.call("argmax")
        t.check_scalar("a0", 4)
        t.execute()

    def test_largest_index_middle(self):
        t = AssemblyTest(self, "argmax.s")
        array0 = t.array([-1, -2, 0, -3, -4])
        t.input_array("a0", array0)
        t.input_scalar("a1", 5)
        t.call("argmax")
        t.check_scalar("a0", 2)
        t.execute()

    @classmethod
    def tearDownClass(cls):
        print_coverage("argmax.s", verbose=False)


class TestDot(TestCase):
    def test_simple(self):
        t = AssemblyTest(self, "dot.s")
        # create arrays in the data section
        array0 = t.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        array1 = t.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        # load array addresses into argument registers
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        # load array attributes into argument registers
        t.input_scalar("a2", len(array0))
        t.input_scalar("a3", 1)
        t.input_scalar("a4", 1)
        # call the `dot` function
        t.call("dot")
        # check the return value
        t.check_scalar("a0", 285)
        t.execute()

    def test_simple_1(self):
        t = AssemblyTest(self, "dot.s")
        # create arrays in the data section
        array0 = t.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        array1 = t.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        # load array addresses into argument registers
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        # load array attributes into argument registers
        t.input_scalar("a2", 3)
        t.input_scalar("a3", 1)
        t.input_scalar("a4", 2)
        # call the `dot` function
        t.call("dot")
        # check the return value
        t.check_scalar("a0", 22)
        t.execute()
    
    def test_zero_length(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([])
        array1 = t.array([])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 0)
        t.input_scalar("a3", 1)
        t.input_scalar("a4", 1)
        t.call("dot")
        t.execute(code=75)
    
    def test_negative_length(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([])
        array1 = t.array([])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", -255)
        t.input_scalar("a3", 1)
        t.input_scalar("a4", 1)
        t.call("dot")
        t.execute(code=75)
    
    def test_zero_stride_first(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([1, 2, 3, 4, 5, 6])
        array1 = t.array([1, 2, 3, 4, 5, 6])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 6)
        t.input_scalar("a3", 0)
        t.input_scalar("a4", 1)
        t.call("dot")
        t.execute(code=76)

    def test_negative_stride_first(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([1, 2, 3, 4, 5, 6])
        array1 = t.array([1, 2, 3, 4, 5, 6])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 6)
        t.input_scalar("a3", -1)
        t.input_scalar("a4", 1)
        t.call("dot")
        t.execute(code=76)
    
    def test_zero_stride_second(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([1, 2, 3, 4, 5, 6])
        array1 = t.array([1, 2, 3, 4, 5, 6])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 6)
        t.input_scalar("a3", 1)
        t.input_scalar("a4", 0)
        t.call("dot")
        t.execute(code=76)
    
    def test_negative_stride_second(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([1, 2, 3, 4, 5, 6])
        array1 = t.array([1, 2, 3, 4, 5, 6])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 6)
        t.input_scalar("a3", 1)
        t.input_scalar("a4", -1)
        t.call("dot")
        t.execute(code=76)
    
    def test_both_negative_stride(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([1, 2, 3, 4, 5, 6])
        array1 = t.array([1, 2, 3, 4, 5, 6])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 6)
        t.input_scalar("a3", -1)
        t.input_scalar("a4", -1)
        t.call("dot")
        t.execute(code=76)
    
    def test_both_zero_stride(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([1, 2, 3, 4, 5, 6])
        array1 = t.array([1, 2, 3, 4, 5, 6])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 6)
        t.input_scalar("a3", 0)
        t.input_scalar("a4", 0)
        t.call("dot")
        t.execute(code=76)
    
    def test_one_element(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([3])
        array1 = t.array([2])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 1)
        t.input_scalar("a3", 1)
        t.input_scalar("a4", 1)
        t.call("dot")
        t.check_scalar("a0", 6)
        t.execute()

    def test_first_stride_greater_than_one(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        array1 = t.array([1, 2, 3])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 3)
        t.input_scalar("a3", 3)
        t.input_scalar("a4", 1)
        t.call("dot")
        t.check_scalar("a0", 30)
        t.execute()

    def test_second_stride_greater_than_one(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([1, 2, 3])
        array1 = t.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 3)
        t.input_scalar("a3", 1)
        t.input_scalar("a4", 3)
        t.call("dot")
        t.check_scalar("a0", 30)
        t.execute()

    def test_both_stride_greater_than_one(self):
        t = AssemblyTest(self, "dot.s")
        array0 = t.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        array1 = t.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        t.input_array("a0", array0)
        t.input_array("a1", array1)
        t.input_scalar("a2", 3)
        t.input_scalar("a3", 3)
        t.input_scalar("a4", 3)
        t.call("dot")
        t.check_scalar("a0", 66)
        t.execute()

    @classmethod
    def tearDownClass(cls):
        print_coverage("dot.s", verbose=False)


class TestMatmul(TestCase):

    def do_matmul(self, m0, m0_rows, m0_cols, m1, m1_rows, m1_cols, result, code=0):
        t = AssemblyTest(self, "matmul.s")
        # we need to include (aka import) the dot.s file since it is used by matmul.s
        t.include("dot.s")

        # create arrays for the arguments and to store the result
        array0 = t.array(m0)
        array1 = t.array(m1)
        array_out = t.array([0] * len(result))

        # load address of input matrices and set their dimensions
        t.input_array("a0", array0)
        t.input_scalar("a1", m0_rows)
        t.input_scalar("a2", m0_cols)
        t.input_array("a3", array1)
        t.input_scalar("a4", m1_rows)
        t.input_scalar("a5", m1_cols)
        # load address of output array
        t.input_array("a6", array_out)

        # call the matmul function
        t.call("matmul")

        # check the content of the output array
        t.check_array(array_out, result)

        # generate the assembly file and run it through venus, we expect the simulation to exit with code `code`
        t.execute(code=code)

    def test_simple(self):
        self.do_matmul(
            [1, 2, 3, 4, 5, 6, 7, 8, 9], 3, 3,
            [1, 2, 3, 4, 5, 6, 7, 8, 9], 3, 3,
            [30, 36, 42, 66, 81, 96, 102, 126, 150]
        )
    
    def test_m1_dimensions_error(self):
        self.do_matmul(
            [], 0, 0,
            [1, 2, 3, 4], 2, 2,
            [0],
            72
        )

        self.do_matmul(
            [], -1, 0,
            [1, 2, 3, 4], 2, 2,
            [0],
            72
        )

        self.do_matmul(
            [], 0, -1,
            [1, 2, 3, 4], 2, 2,
            [0],
            72
        )

        self.do_matmul(
            [], -1, -1,
            [1, 2, 3, 4], 2, 2,
            [0],
            72
        )

        self.do_matmul(
            [], 1, 0,
            [1, 2, 3, 4], 2, 2,
            [0],
            72
        )

        self.do_matmul(
            [], 0, 1,
            [1, 2, 3, 4], 2, 2,
            [0],
            72
        )

        self.do_matmul(
            [], 1, -1,
            [1, 2, 3, 4], 2, 2,
            [0],
            72
        )

        self.do_matmul(
            [], -1, 1,
            [1, 2, 3, 4], 2, 2,
            [0],
            72
        )

    def test_m2_dimensions_error(self):
        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [], 0, 0,
            [0],
            73
        )

        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [], -1, 0,
            [0],
            73
        )

        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [], 0, -1,
            [0],
            73
        )

        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [], -1, -1,
            [0],
            73
        )

        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [], 1, 0,
            [0],
            73
        )

        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [], 0, 1,
            [0],
            73
        )

        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [], 1, -1,
            [0],
            73
        )

        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [], -1, 1,
            [0],
            73
        )

    def test_check_m1_dimensions_before_m2_dimensions(self):
        self.do_matmul(
            [], 0, 0,
            [], 0, 0,
            [0],
            72
        )

    def test_check_dimensions_before_match(self):
        self.do_matmul(
            [], 2, 3,
            [], 2, 0,
            [0],
            73
        )

    def test_m1_m2_do_not_match(self):
        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [4, 5, 6, 7], 3, 2,
            [0],
            74
        )
    
    def test_one_element(self):
        self.do_matmul(
            [2], 1, 1,
            [3], 1, 1,
            [6]
        )
    
    def test_row_vector_mul_column_vector(self):
        self.do_matmul(
            [1, 2, 3], 1, 3,
            [4, 5, 6], 3, 1,
            [32]
        )

    def test_column_vector_mul_row_vector(self):
        self.do_matmul(
            [1, 2, 3], 3, 1,
            [4, 5, 6], 1, 3,
            [4, 5, 6, 8, 10, 12, 12, 15, 18]
        )
    
    def test_row_vector_mul_matrix(self):
        self.do_matmul(
            [1, 2, 3], 1, 3,
            [4, 5, 6, 7, 8, 9], 3, 2,
            [40, 46]
        )
    
    def test_matrix_mul_column_vector(self):
        self.do_matmul(
            [1, 2, 3, 4, 5, 6], 2, 3,
            [7, 8, 9], 3, 1,
            [50, 122]
        )

    def test_matrix_mul_matrix(self):
        self.do_matmul(
            [1, 2, 3, 4, 5, 6], 2, 3,
            [7, 8, 9, 10, 11, 12], 3, 2,
            [58, 64, 139, 154]
        )

    def test_square_matrix(self):
        self.do_matmul(
            [1, 2, 3, 4], 2, 2,
            [5, 6, 7, 8], 2, 2,
            [19, 22, 43, 50]
        )


    @classmethod
    def tearDownClass(cls):
        print_coverage("matmul.s", verbose=False)


class TestReadMatrix(TestCase):

    def do_read_matrix(self, fail='', code=0):
        t = AssemblyTest(self, "read_matrix.s")
        # load address to the name of the input file into register a0
        t.input_read_filename("a0", "inputs/test_read_matrix/test_input.bin")

        # allocate space to hold the rows and cols output parameters
        rows = t.array([-1])
        cols = t.array([-1])

        # load the addresses to the output parameters into the argument registers
        t.input_array("a1", rows)
        t.input_array("a2", cols)

        # call the read_matrix function
        t.call("read_matrix")

        # check the output from the function
        t.check_array(rows, [3])
        t.check_array(cols, [3])
        t.check_array_pointer("a0", [1, 2, 3, 4, 5, 6, 7, 8, 9])

        # generate assembly and run it through venus
        t.execute(fail=fail, code=code)

    def test_simple(self):
        self.do_read_matrix()
    
    def test_malloc_error(self):
        self.do_read_matrix(fail="malloc", code=88)

    def test_fopen_error(self):
        self.do_read_matrix(fail="fopen", code=90)
    
    def test_fread_error(self):
        self.do_read_matrix(fail="fread", code=91)

    def test_fclose_error(self):
        self.do_read_matrix(fail="fclose", code=92)

    def test_one_element(self):
        t = AssemblyTest(self, "read_matrix.s")
        # load address to the name of the input file into register a0
        t.input_read_filename("a0", "inputs/test_read_matrix/test_one_element.bin")

        # allocate space to hold the rows and cols output parameters
        rows = t.array([-1])
        cols = t.array([-1])

        # load the addresses to the output parameters into the argument registers
        t.input_array("a1", rows)
        t.input_array("a2", cols)

        # call the read_matrix function
        t.call("read_matrix")

        # check the output from the function
        t.check_array(rows, [1])
        t.check_array(cols, [1])
        t.check_array_pointer("a0", [666])

        # generate assembly and run it through venus
        t.execute()

    def test_row_vector(self):
        t = AssemblyTest(self, "read_matrix.s")
        # load address to the name of the input file into register a0
        t.input_read_filename("a0", "inputs/test_read_matrix/test_row_vector.bin")

        # allocate space to hold the rows and cols output parameters
        rows = t.array([-1])
        cols = t.array([-1])

        # load the addresses to the output parameters into the argument registers
        t.input_array("a1", rows)
        t.input_array("a2", cols)

        # call the read_matrix function
        t.call("read_matrix")

        # check the output from the function
        t.check_array(rows, [7])
        t.check_array(cols, [1])
        t.check_array_pointer("a0", [7, 6, 5, 1, 2, 3, 4])

        # generate assembly and run it through venus
        t.execute()

    def test_column_vector(self):
        t = AssemblyTest(self, "read_matrix.s")
        # load address to the name of the input file into register a0
        t.input_read_filename("a0", "inputs/test_read_matrix/test_column_vector.bin")

        # allocate space to hold the rows and cols output parameters
        rows = t.array([-1])
        cols = t.array([-1])

        # load the addresses to the output parameters into the argument registers
        t.input_array("a1", rows)
        t.input_array("a2", cols)

        # call the read_matrix function
        t.call("read_matrix")

        # check the output from the function
        t.check_array(rows, [1])
        t.check_array(cols, [7])
        t.check_array_pointer("a0", [4, 3, 2, 1, 5, 6, 7])

        # generate assembly and run it through venus
        t.execute()


    @classmethod
    def tearDownClass(cls):
        print_coverage("read_matrix.s", verbose=False)


class TestWriteMatrix(TestCase):

    def do_write_matrix(self, fail='', code=0):
        t = AssemblyTest(self, "write_matrix.s")
        outfile = "outputs/test_write_matrix/student.bin"
        # load output file name into a0 register
        t.input_write_filename("a0", outfile)
        # load input array and other arguments
        t.input_array("a1", t.array([1, 2, 3, 4, 5, 6, 7, 8, 9]))
        t.input_scalar("a2", 3)  # rows
        t.input_scalar("a3", 3)  # cols
        # call `write_matrix` function
        t.call("write_matrix")
        # generate assembly and run it through venus
        t.execute(fail=fail, code=code)
        # compare the output file against the reference
        if code == 0:
            t.check_file_output(outfile, "outputs/test_write_matrix/reference.bin")

    def test_simple(self):
        self.do_write_matrix()

    def test_fopen_error(self):
        self.do_write_matrix(fail="fopen", code=93)

    def test_fwrite_error(self):
        self.do_write_matrix(fail="fwrite", code=94)

    def test_fclose_error(self):
        self.do_write_matrix(fail="fclose", code=95)

    def test_one_element(self):
        t = AssemblyTest(self, "write_matrix.s")
        outfile = "outputs/test_write_matrix/one_element.bin"
        # load output file name into a0 register
        t.input_write_filename("a0", outfile)
        # load input array and other arguments
        t.input_array("a1", t.array([666]))
        t.input_scalar("a2", 1)
        t.input_scalar("a3", 1)
        # call `write_matrix` function
        t.call("write_matrix")
        # generate assembly and run it through venus
        t.execute()
        # compare the output file against the reference
        t.check_file_output(outfile, "outputs/test_write_matrix/test_one_element.bin")
    
    def test_row_vector(self):
        t = AssemblyTest(self, "write_matrix.s")
        outfile = "outputs/test_write_matrix/row_vector.bin"
        # load output file name into a0 register
        t.input_write_filename("a0", outfile)
        # load input array and other arguments
        t.input_array("a1", t.array([7, 6, 5, 1, 2, 3, 4]))
        t.input_scalar("a2", 7)
        t.input_scalar("a3", 1)
        # call `write_matrix` function
        t.call("write_matrix")
        # generate assembly and run it through venus
        t.execute()
        # compare the output file against the reference
        t.check_file_output(outfile, "outputs/test_write_matrix/test_row_vector.bin")
    
    def test_column_vector(self):
        t = AssemblyTest(self, "write_matrix.s")
        outfile = "outputs/test_write_matrix/column_vector.bin"
        # load output file name into a0 register
        t.input_write_filename("a0", outfile)
        # load input array and other arguments
        t.input_array("a1", t.array([4, 3, 2, 1, 5, 6, 7]))
        t.input_scalar("a2", 1)
        t.input_scalar("a3", 7)
        # call `write_matrix` function
        t.call("write_matrix")
        # generate assembly and run it through venus
        t.execute()
        # compare the output file against the reference
        t.check_file_output(outfile, "outputs/test_write_matrix/test_column_vector.bin")

    @classmethod
    def tearDownClass(cls):
        print_coverage("write_matrix.s", verbose=False)


class TestClassify(TestCase):

    def make_test(self):
        t = AssemblyTest(self, "classify.s")
        t.include("argmax.s")
        t.include("dot.s")
        t.include("matmul.s")
        t.include("read_matrix.s")
        t.include("relu.s")
        t.include("write_matrix.s")
        return t

    def test_simple0_input0(self):
        t = self.make_test()
        out_file = "outputs/test_basic_main/student0.bin"
        ref_file = "outputs/test_basic_main/reference0.bin"
        args = ["inputs/simple0/bin/m0.bin", "inputs/simple0/bin/m1.bin",
                "inputs/simple0/bin/inputs/input0.bin", out_file]
        # call classify function
        t.call("classify")
        # generate assembly and pass program arguments directly to venus
        t.execute(args=args)
        # compare the output file and
        t.check_file_output(out_file, ref_file)
        # compare the classification output with `check_stdout`
        t.check_stdout("2")

    def test_missing_arguments(self):
        t = self.make_test()
        out_file = "outputs/test_basic_main/student0.bin"
        ref_file = "outputs/test_basic_main/reference0.bin"
        args = ["inputs/simple0/bin/m0.bin", "inputs/simple0/bin/m1.bin",
                "inputs/simple0/bin/inputs/input0.bin"]
        # call classify function
        t.call("classify")
        # generate assembly and pass program arguments directly to venus
        t.execute(args=args, code=89)

    def test_too_many_arguments(self):
        t = self.make_test()
        out_file = "outputs/test_basic_main/student0.bin"
        ref_file = "outputs/test_basic_main/reference0.bin"
        args = ["inputs/simple0/bin/m0.bin", "inputs/simple0/bin/m1.bin",
                "inputs/simple0/bin/inputs/input0.bin", out_file, "extra_arg"]
        # call classify function
        t.call("classify")
        # generate assembly and pass program arguments directly to venus
        t.execute(args=args, code=89)
    
    def test_malloc_error(self):
        t = self.make_test()
        out_file = "outputs/test_basic_main/student0.bin"
        ref_file = "outputs/test_basic_main/reference0.bin"
        args = ["inputs/simple0/bin/m0.bin", "inputs/simple0/bin/m1.bin",
                "inputs/simple0/bin/inputs/input0.bin", out_file]
        # call classify function
        t.call("classify")
        # generate assembly and pass program arguments directly to venus
        t.execute(args=args, fail="malloc", code=88)

    @classmethod
    def tearDownClass(cls):
        print_coverage("classify.s", verbose=False)


class TestMain(TestCase):

    def run_main(self, inputs, output_id, label):
        args = [f"{inputs}/m0.bin", f"{inputs}/m1.bin", f"{inputs}/inputs/input0.bin",
                f"outputs/test_basic_main/student{output_id}.bin"]
        reference = f"outputs/test_basic_main/reference{output_id}.bin"
        t = AssemblyTest(self, "main.s", no_utils=True)
        t.call("main")
        t.execute(args=args, verbose=False)
        t.check_stdout(label)
        t.check_file_output(args[-1], reference)

    def test0(self):
        self.run_main("inputs/simple0/bin", "0", "2")

    def test1(self):
        self.run_main("inputs/simple1/bin", "1", "1")

    def test2(self):
        self.run_main("inputs/simple2/bin", "2", "7")

    def run_mnist(self, inputs, output_id, input_file_name, label):
        command = f"java -jar ../tools/venus.jar -ms -1 ../src/main.s ../{inputs}/m0.bin ../{inputs}/m1.bin ../{inputs}/inputs/{input_file_name} ../outputs/test_mnist_main/student{output_id}.bin"
        classfication = subprocess.run(command, capture_output=True, text=True, shell=True)
        self.assertEqual(classfication.stdout, label)
    
    def test_mnist0(self):
        self.run_mnist("inputs/mnist/bin", "0", "mnist_input0.bin", "6\n")

    def test_mnist1(self):
        self.run_mnist("inputs/mnist/bin", "0", "mnist_input1.bin", "9\n")

    # def test_mnist2(self):
    #     self.run_mnist("inputs/mnist/bin", "0", "mnist_input2.bin", "7\n")
    
    def test_mnist3(self):
        self.run_mnist("inputs/mnist/bin", "0", "mnist_input3.bin", "2\n")

    def test_mnist4(self):
        self.run_mnist("inputs/mnist/bin", "0", "mnist_input4.bin", "9\n")
    
    def test_mnist5(self):
        self.run_mnist("inputs/mnist/bin", "0", "mnist_input5.bin", "4\n")
    
    def test_mnist6(self):
        self.run_mnist("inputs/mnist/bin", "0", "mnist_input6.bin", "4\n")

    # def test_mnist7(self):
    #     self.run_mnist("inputs/mnist/bin", "0", "mnist_input7.bin", "2\n")
    
    def test_mnist8(self):
        self.run_mnist("inputs/mnist/bin", "0", "mnist_input8.bin", "7\n")