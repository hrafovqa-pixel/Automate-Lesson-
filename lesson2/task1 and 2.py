#1.Create git repository  - done

#2.You have 2 companies with people. One of the companies, let it be Eleks, was taken over by Toshiba.
# Show it in code. Keep in mind that people with the same name can be in both companies

Eleks = [ 'Peter' , 'Ihor' , 'Oleksandr' , 'David' , 'Sergey' , 'Miroslav']
Toshiba = [ 'Peter' , 'Ihor' , 'Oleksandra' , 'Mark' , 'Vasil' , 'Volodya']
Toshiba.extend(Eleks)
print(Toshiba)
