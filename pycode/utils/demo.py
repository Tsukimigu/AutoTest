import jinja2

s1 = "len('123456')"
print(s1)

print(eval(s1))

s2='{"name":"张三","age":23}'
print(s2,type(s2))

print(eval(s2),type(eval(s2)))
s3 = "{{name}}"
s4 = {"name":"李四"}

res = jinja2.Template(s3).render(s4)
print(res,type(res))
