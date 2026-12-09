import re

# text = "Python is a high level, interpreted programing language. i am learning Python"
#
# result = re.findall(r"Python", text)
# print(result)
#
# text_2= "cat cat cot cut tic toc"
# result_2 = re.findall(r"c.t", text_2)
# print(result_2)
#
# text_3= "cat cat cot cut tic toc coat"
# result_3 = re.findall(r"c[ao]t", text_3)
# print(result_3)
#
# text_4 = "cat1 cat2 cat3 cat4 cat5 cat 66 cat cat777"
# result_4 = re.findall(r"cat[1-9]", text_4)
# print(result_4)
#
#
# text_5 = " cat caat caaat  cot coooot cut tic toc coat"

# text = "<b>bold</b><b>main</b><i>italic</i><u>underline</u><b>ret_cat777</b>"
# result = re.findall(r"<b>.*</b>", text)
# print(result)
#
# text = "My name is Alex. I am 25 years old. My surname is Black."
# result = re.findall(r"My name is (\w+).*I am (\d+).*My surname is (\w+)", text)
# print(result)

text = "Data: 2023-01-01, new data:"
result = re.findall(r"(\d+)", text)
print(result)
print(type(result))

