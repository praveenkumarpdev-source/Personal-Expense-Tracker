import numpy as np
np.version.version
lst = [1,2,3,4,5]
np_arr = np.array(lst)
print(np_arr)
print(len(np_arr))
print(np_arr * 2)

import webbrowser
url_list = [
    'http://www.python.org',
    'https://www.linkedin.com/in/asabeneh/',
    'https://github.com/Asabeneh',
    'https://twitter.com/Asabeneh',
]

for url in url_list:
    webbrowser.open_new_tab(url)

import requests

url = 'https://www.w3.org/TR/PNG/iso_8859-1.txt'
response = requests.get(url)
print(response)
print(response.status_code)
print(response.headers)
print(response.text)