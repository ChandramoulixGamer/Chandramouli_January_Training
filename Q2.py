def add_order(order_id, orders=None): #function to accept id and return Order history
    if orders is None:
        orders = []
    orders.append(order_id)
    return orders

order_history = add_order(101) #sample calls us 
print(order_history)

order_history = add_order(102, order_history)
print(order_history)
