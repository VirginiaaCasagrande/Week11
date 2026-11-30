from database.DAO import DAO

authors = DAO.read_all_authors()
for author in authors:
    print (author)


rows = DAO.read_all_collaborations()
for row in rows:
    print (row)