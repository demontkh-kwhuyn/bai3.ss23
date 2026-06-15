def indexing(id, data):
    list_id = [id['flight_id']for id in data]
    if id in list_id:
        return list_id.index(id)
    else:
        return -1