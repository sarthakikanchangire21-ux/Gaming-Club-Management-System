# Gaming Club Management System
#-----------
# List Members
# ----------------
members = ["Rahul", "Raj", "Om"]
print("original members:")
print(members)

# append()
members.append("Priya")
print("\nAfter append():")
print(members)

# remove()
members.remove("Om")
print("\nAfter remove():")
print(members)

# insert()
members.insert( 1, "Sarthaki")
print("\nAfter insert():")
print(members)

# pop()
removed_member = members.pop()
print("removed member:", removed_member)
print("\nAfter pop():", members)

# sort()
members.sort()
print("\nAfter sort():", members)

print("\nTotal members:", len(members))


#-----------
# Tuple: Club Information
# ----------------
club_info = {"Gaming Club", "Stellar Information Technology", "pune",2026}

print("\nClub Information:")
print(club_info)

#count()
print("Count of 2026 in club_info:", list(club_info).count(2026))

#index()
print("Index of 'pune' in club_info:", list(club_info).index("pune"))


#-----------
# set: Unique Skills
# ----------------
skills = {"Python", "Gaming", "AI"}

print("\n===== Member Skills =====")
print("Original Skills:", skills)

#add()
skills.add("GitHub")
print("\nAfter add():", skills)

#remove()
skills.remove("Gaming")
print("\nAfter remove():", skills)

extra_skills = {"Machine Learning", "Data Analytics", "Git"}

#union()
all_skills = skills.union(extra_skills)
print("\nUnion of skills:", all_skills)

#intersection()
common_skills = skills.intersection(extra_skills)
print("Common skills:", common_skills)

print("\n===== Program Completed Successfully =====")