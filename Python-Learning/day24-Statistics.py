#Importing numpy
import numpy as np
#checking the version of numpy package.
print('numpy:', np.__version__)
#Checking the available methods.
print(dir(np))

#Normal python list and two-dimensional list.

l1 = [1, 2, 3, 4, 5]
print('Type:', type(l1))
print('Array:', l1)
two_dim_list = [[1, 2, 3], [4, 5, 6]]
print('Two-dimensional List:', two_dim_list)

#Creating a numpy array from a python list.

numpy_array = np.array(l1)
print('Type:', type(numpy_array))
print('Array:', numpy_array)

#Creating a float numpy array.

py_list = [1, 2, 3, 4, 5]

numpy_float_array = np.array(py_list, dtype='float')
print('Type:', type(numpy_float_array))
print('Array:', numpy_float_array)

#Creating a boolean numpy array from list
numpy_bool_array = np.array([1, 0, 3, 0, 5], dtype='bool')
print(numpy_bool_array)

#Creating a numpy array from a two-dimensional list.
two_dim_list = [[1, 2, 3], [4, 5, 6]]
numpy_2d_array = np.array(two_dim_list)
print('Type:', type(numpy_2d_array))
print('Array:', numpy_2d_array)

#converting a numpy array to a python list.
np_tolist = numpy_2d_array.tolist()
print('Type:', type(np_tolist))
print('List:', np_tolist)

nums = np.array([1, 2, 3, 4, 5])
print(nums)
print('shape of nums: ', nums.shape)
numpy_two_dimensional_list = np.array([[0,1,2],[3,4,5],[6,7,8]])
print(numpy_two_dimensional_list)
print('shape of numpy_two_dimensional_list: ', numpy_two_dimensional_list.shape)
three_by_four_array = np.array([[0, 1, 2, 3],
        [4,5,6,7],
        [8,9,10,11]])
print(three_by_four_array)
print('shape of three_by_four_array: ', three_by_four_array.shape)