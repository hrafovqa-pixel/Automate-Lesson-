#3. You have 3 groups of people casino_blacklist, poker_blacklist, alcohol_blacklist.
# Names of people in the format "John Dow" first and second name. Find those who are on all blacklists.

casino_blacklist = { 'Mike Like' , 'Ihor Ivanyuk' , 'Peter Hrafov' , 'Mark Kuzevalo' , 'Vasil Drozd'}
poker_blacklist = { 'Nazar Rudyk' , 'Peter Hrafov' , 'Oleksandra Tsvet' , 'Mark Kuzevalo' , 'MikeLike' , 'Volodya'}
alcohol_blacklist = { 'Peter Hrafov' , 'Ihor Ivanyuk' , 'Oleksandra Tsvet' , 'Mark Kuzevalo' , 'Mike Like'}

print(casino_blacklist.intersection(poker_blacklist, alcohol_blacklist))
