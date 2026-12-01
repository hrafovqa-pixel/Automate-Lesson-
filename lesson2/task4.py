#You have two groups of people. One group consists of omnivores, the other only vegetarians. 
# An omnivore is a vegetarian but a vegetarian is not an omnivore. 
# Display a list of guests who can eat vegetables and herbs.

group1 = {'person_1_vseid', 'person_2_vseid', 'person_3_vseid', 'person_4_vseid'}
group2 = {'person_10_neid', 'person_11_neid', 'person_13_neid', 'person_14_neid'}

result = group1.union(group2)
print (result)