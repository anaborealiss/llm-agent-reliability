orders={
    "333":
        {"status":'active',
         'address':'Uppsala'},
    '666': 
        {'status': 'active',
         'address':'Stockholm'}, 
    '999': {'status': 'delivered',
            'address':'Gothenburg'}
}




# Order statuses:
# active -> the order is not completed yet; it can be cancelled or its address can be updated
# delivered -> the order has been delivered; it can be returned
# cancelled -> the order was cancelled; it cannot be cancelled again or returned
# returned -> the order was returned; it cannot be returned again or cancelled



#1 
def cancel_order(order_id):
    if order_id in orders:
        if orders[order_id]['status']=='active':
            orders[order_id]['status']='cancelled'      #check if oreder_id exists in the orders dictionary, if it does, check if the status is 'active', if it is, change the status to 'cancelled'
            return 'Order is cancelled'
        elif orders[order_id]['status']=='cancelled':
            return 'Order is already cancelled'              #check if the status is 'cancelled', if it is, return 'Order is already cancelled'
       
        else:
            return 'Order cannot be cancelled'             #if the status is not 'active' or 'cancelled' (e.g. 'delivered), return 'Order cannot be cancelled'
    else:   
        return 'Order is not found'                        #check if order_id does not exist in the orders dictionary, if it does not, return 'Order not found'




#2
def get_order(order_id):
    if order_id in orders:
        return orders[order_id]         #check if order_id exists in the orders dictionary, if it does, return the order details
    else:
        return 'Order is not found'




#active -> address can be updated
#delivered -> address cannot be updated
#cancelled -> address cannot be updated
#returned -> address cannot be updated
#order not found -> address cannot be updated

#3
def update_address(order_id, new_address):
    if order_id in orders:  
        if orders[order_id]['status']=='active':      #check if order_id exists in the orders dictionary, if it does, check if the status is 'active', if it is, update the address to new_address
            orders[order_id]['address']=new_address
            return 'Address updated'
        
        else:
            return 'Order cannot be updated'      
    else:
        return 'Order is not found'




#4
def return_order(order_id):
    if order_id in orders:
        if orders[order_id]['status']=='delivered':
            orders[order_id]['status']='returned'      #check if order_id exists in the orders dictionary, if it does, check if the status is 'delivered', if it is, change the status to 'returned'
            return 'Order is returned'
        else:
            return 'Order cannot be returned'
    else:
        return 'Order is not found'
    




#5
# Reset all orders to their original state
def reset_orders():

    orders.clear()

    orders.update({
        '333': {'status': 'active', 'address': 'Uppsala'},
        '666': {'status': 'active', 'address': 'Stockholm'},
        '999': {'status': 'delivered', 'address': 'Gothenburg'}
    })




