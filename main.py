student_data = {'id1' : {'name': 'Carlo', 'age': 14, 'class': 9, 'subjects': 'Biology, Physics, Chemistry'}, 
                'id2' : {'name': 'Edward', 'age': 16, 'class': 9, 'subjects': 'English Literature, History, Economics'},
                'id3' :  {'name': 'Carlo', 'age': 14, 'class': 9, 'subjects': 'Biology, Physics, Chemistry'}, 
                'id4' : {'name' : 'Sam', 'age': 15, 'class': 9, 'subjects': 'Ethics and Moral Science, Computer Science, Geography'},}

result = {}
seen_keys = []

for student_id, details in student_data.items():
    unique_key = (details['name'], details['age'], details['class'], details['subjects'])
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

for k, v in result.items():
    print(k, ":", v)
 


