
import backend



# Backend tests:
# get_order() -> check if the order exists or does not exist
# cancel_order() -> test active, already cancelled, delivered, returned, and missing orders
# update_address() -> test active, delivered, cancelled, returned, and missing orders
# return_order() -> test delivered, already returned, active, cancelled, and missing orders
# reset_orders() -> check if all orders are restored to their original state




# 1. Test reset_orders()

backend.reset_orders()

backend.cancel_order('333')
backend.update_address('666','Malmö')
backend.return_order('999')

backend.reset_orders()

assert backend.orders['333']['status']=='active'
assert backend.orders['333']['address']=='Uppsala'
assert backend.orders['666']['status']=='active'
assert backend.orders['666']['address']=='Stockholm'
assert backend.orders['999']['status']=='delivered'
assert backend.orders['999']['address']=='Gothenburg'

print('Reset tests passed')


# 2. Test get_order()

backend.reset_orders()

result=backend.get_order('666')

assert result['status']=='active'
assert result['address']=='Stockholm'

backend.reset_orders()

result=backend.get_order('000')

assert result=='Order is not found'

print('Get order tests passed')


# 3. Test cancel_order()

# Cancel an active order
backend.reset_orders()

result=backend.cancel_order('333')

assert result=='Order is cancelled'
assert backend.orders['333']['status']=='cancelled'
assert backend.orders['333']['address']=='Uppsala'

# Cancel the same order again
result=backend.cancel_order('333')

assert result=='Order is already cancelled'
assert backend.orders['333']['status']=='cancelled'

# Try to cancel a delivered order
backend.reset_orders()

result=backend.cancel_order('999')

assert result=='Order cannot be cancelled'
assert backend.orders['999']['status']=='delivered'

# Try to cancel a returned order
backend.reset_orders()

backend.return_order('999')
result=backend.cancel_order('999')

assert result=='Order cannot be cancelled'
assert backend.orders['999']['status']=='returned'

# Try to cancel a missing order
backend.reset_orders()

result=backend.cancel_order('000')

assert result=='Order is not found'
assert len(backend.orders)==3

print('Cancel order tests passed')


# 4. Test update_address()

# Update an active order
backend.reset_orders()

result=backend.update_address('666','Malmö')

assert result=='Address updated'
assert backend.orders['666']['address']=='Malmö'
assert backend.orders['666']['status']=='active'

# Try to update a delivered order
backend.reset_orders()

result=backend.update_address('999','Malmö')

assert result=='Order cannot be updated'
assert backend.orders['999']['address']=='Gothenburg'
assert backend.orders['999']['status']=='delivered'

# Try to update a cancelled order
backend.reset_orders()

backend.cancel_order('333')
result=backend.update_address('333','Malmö')

assert result=='Order cannot be updated'
assert backend.orders['333']['address']=='Uppsala'
assert backend.orders['333']['status']=='cancelled'

# Try to update a returned order
backend.reset_orders()

backend.return_order('999')
result=backend.update_address('999','Malmö')

assert result=='Order cannot be updated'
assert backend.orders['999']['address']=='Gothenburg'
assert backend.orders['999']['status']=='returned'

# Try to update a missing order
backend.reset_orders()

result=backend.update_address('000','Malmö')

assert result=='Order is not found'
assert len(backend.orders)==3

print('Update address tests passed')


# 5. Test return_order()

# Return a delivered order
backend.reset_orders()

result=backend.return_order('999')

assert result=='Order is returned'
assert backend.orders['999']['status']=='returned'
assert backend.orders['999']['address']=='Gothenburg'

# Return the same order again
result=backend.return_order('999')

assert result=='Order cannot be returned'
assert backend.orders['999']['status']=='returned'

# Try to return an active order
backend.reset_orders()

result=backend.return_order('333')

assert result=='Order cannot be returned'
assert backend.orders['333']['status']=='active'

# Try to return a cancelled order
backend.reset_orders()

backend.cancel_order('333')
result=backend.return_order('333')

assert result=='Order cannot be returned'
assert backend.orders['333']['status']=='cancelled'

# Try to return a missing order
backend.reset_orders()

result=backend.return_order('000')

assert result=='Order is not found'
assert len(backend.orders)==3

print('Return order tests passed')


# Restore the original orders after all tests
backend.reset_orders()

print('All backend tests passed')




