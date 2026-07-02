# Student Manager

#----------List-----------
students = ["Rahul", "Sarthaki", "Shambhavi"]
print("OriginalStudent List:")
print(students)

# append()
students.append("Sharda")
print("\n After append():")
print(students)

# remove()
students.remove("Sarthaki")
print("\n After remove():")
print(students)

# insert()
students.insert(1, "Sarthaki")
print("\n After insert():")
print(students)

# len()
print("\n Total Students:", len(students))



##----------Tuple-----------
college = ("IIT", "Trichy", 2026)
print("\n College Information:")
print(college)

#index()
print("\n Index of 'Trichy':", college.index("Trichy"))

# count()
print("\n Count of 2026:", college.count(2026))



#-----------Set-------------
skills = {"Python", "Git", "AI", "Data Science"}
print("\n Original Skills :")
print(skills)

# add()
skills.add("machine learning")
print("\n After add():")
print(skills)

# remove()
skills.remove("Data Science")
print("\n After remove():")
print(skills)

# union()
new_skills = {"Data Analysis", "AI"}
print("\n Union :")
print(skills.union(new_skills))

# intersection()
print("\n Intersection :")
print(skills.intersection(new_skills))
