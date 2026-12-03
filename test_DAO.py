from database.DAO import DAO

authors = DAO.read_all_authors()
for author in authors:
    print (author)

#sorted_authors = sorted(authors)   per poter fare questo inserisco il metodo __lt__ nella classe Author
#for author in sorted_authors:
#   print(author)


#rows = DAO.read_all_collaborations()
#for row in rows:
    #print (row)