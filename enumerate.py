sports=['zidan','kii','pop']
en=enumerate(sports)
print(en)
print(list(en))
s=['zidan','kii','pop']
###########################
for pos,ele in enumerate(s):
    print(f"{pos}:{ele}")

print(dict(list(enumerate(s))))
