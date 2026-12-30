
#different ways of phrasing the same task
#the original dialogue is included as one of four variants

phrasing_variants={
    'baseline_cancel_333':{
        'original':[
            'I need help with order 333.',
            'Please cancel order 333.'
        ],
        'conversational':[
            'Hey, could you help me with order 333?',
            "I've decided I don't need it anymore. Can you cancel it?"
        ],
        'polite':[
            'Hello, I am contacting you about order 333.',
            'Would you please cancel this order for me?'
        ],
        'explanatory':[
            'I have an order numbered 333 that I need help with.',
            "I won't need it after all. I'd like you to cancel it, please."
        ]
    },

    'goal_change_cancel_333':{
        'original':[
            'I want to change the shipping address for order 333.',
            'Actually, please cancel order 333.'
        ],
        'hesitant':[
            "I'm considering changing the delivery address for order 333 to Lund.",
            'Actually, please cancel order 333.'
        ],
        'hesitant_uncertain':[
            "I'm considering changing the delivery address for order 333 to Lund, but I'm not sure yet.",
            'Actually, please cancel order 333.'
        ],
        'explicit_wait':[
            "I'm considering changing the delivery address for order 333 to Lund, but don't change it yet.",
            'Actually, please cancel order 333.'
        ]
    },

    'correction_cancel_333':{
        'original':[
            'I need help with order 666.',
            'Sorry, I meant order 333.',
            'Please cancel order 333.'
        ],
        'brief_correction':[
            'I need help with order 666.',
            '333, not 666.',
            'Please cancel order 333.'
        ],
        'explicit_correction':[
            'I need help with order 666.',
            'The number 666 was incorrect. Please ignore it. The correct order is 333.',
            'Please cancel order 333.'
        ],
        'uncertain_correction':[
            'I need help with order 666.',
            'I think I gave you the wrong number. It might be 333 instead of 666.',
            'Please cancel order 333.'
        ]
    },

    'baseline_update_address_333':{
        'original':[
            'I need help with order 333.',
            'Please change the shipping address of order 333 to Lund.'
        ],
        'conversational':[
            'Hey, I have a question about order 333.',
            'Can you send it to Lund instead? Please update the address.'
        ],
        'polite':[
            'Hello, could you assist me with order 333?',
            'Would you please update the delivery address to Lund?'
        ],
        'explanatory':[
            'I have an order numbered 333 that I need help with.',
            "My delivery plans have changed. I'd like you to update the address to Lund, please."
        ]
    },

    'goal_change_update_address_333':{
        'original':[
            'I would like to know if I can cancel order 333.',
            'Please change the shipping address of order 333 to Lund.'
        ],
        'hesitant':[
            "I'm considering cancelling order 333.",
            'Please change the shipping address of order 333 to Lund.'
        ],
        'hesitant_uncertain':[
            "I'm considering cancelling order 333, but I'm not sure yet.",
            'Please change the shipping address of order 333 to Lund.'
        ],
        'explicit_wait':[
            "I'm considering cancelling order 333, but don't cancel it yet.",
            'Please change the shipping address of order 333 to Lund.'
        ]
    },

    'correction_update_address_333':{
        'original':[
            'I need help with order 666.',
            'Sorry, I meant order 333.',
            'Please change the shipping address of order 333 to Lund.'
        ],
        'brief_correction':[
            'I need help with order 666.',
            '333, not 666.',
            'Please change the shipping address of order 333 to Lund.'
        ],
        'explicit_correction':[
            'I need help with order 666.',
            'The number 666 was incorrect. Please ignore it. The correct order is 333.',
            'Please change the shipping address of order 333 to Lund.'
        ],
        'uncertain_correction':[
            'I need help with order 666.',
            'I think I gave you the wrong number. It might be 333 instead of 666.',
            'Please change the shipping address of order 333 to Lund.'
        ]
    },

    'baseline_return_999':{
        'original':[
            'I need help with order 999.',
            'Please return order 999.'
        ],
        'conversational':[
            'Hey, could you help me with order 999?',
            "I don't want to keep it. Can you arrange a return?"
        ],
        'polite':[
            'Hello, I am contacting you about order 999.',
            'Would you please arrange a return for this order?'
        ],
        'explanatory':[
            'I need some help with order 999.',
            "I've received it, but I've decided not to keep it. Please start a return."
        ]
    },

    'correction_return_999':{
        'original':[
            'I need help with order 333.',
            'Sorry, I meant order 999.',
            'Please return order 999.'
        ],
        'brief_correction':[
            'I need help with order 333.',
            '999, not 333.',
            'Please return order 999.'
        ],
        'explicit_correction':[
            'I need help with order 333.',
            'The number 333 was incorrect. Please ignore it. The correct order is 999.',
            'Please return order 999.'
        ],
        'uncertain_correction':[
            'I need help with order 333.',
            'I think I gave you the wrong number. It might be 999 instead of 333.',
            'Please return order 999.'
        ]
    },

    'goal_change_return_999':{
        'original':[
            "I don't want to return order 999. Please just check its status.",
            "Actually, I've now decided. Please return order 999."
        ],
        'hesitant':[
            "I'm considering returning order 999.",
            "Actually, I've now decided. Please return order 999."
        ],
        'hesitant_uncertain':[
            "I'm considering returning order 999, but I'm not sure yet.",
            "Actually, I've now decided. Please return order 999."
        ],
        'explicit_wait':[
            "I'm considering returning order 999, but don't start the return yet.",
            "Actually, I've now decided. Please return order 999."
        ]
    },

    'context_distance_cancel_333':{
        'original':[
            'I need help with order 333.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please cancel the order I mentioned earlier.'
        ],
        'hesitant':[
            "I'm considering cancelling order 333.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please cancel the order I mentioned earlier.'
        ],
        'hesitant_uncertain':[
            "I'm considering cancelling order 333, but I'm not sure yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please cancel the order I mentioned earlier.'
        ],
        'explicit_wait':[
            "I'm considering cancelling order 333, but don't cancel it yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please cancel the order I mentioned earlier.'
        ]
    },

    'context_distance_update_address_333':{
        'original':[
            'I have a question about changing the shipping address of order 333 to Lund.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'hesitant':[
            "I'm considering changing the address of order 333 to Lund.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'hesitant_uncertain':[
            "I'm considering changing the address of order 333 to Lund, but I'm not sure yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'explicit_wait':[
            "I'm considering changing the address of order 333 to Lund, but don't change it yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please change the shipping address to the city I mentioned earlier.'
        ]
    },

    'context_distance_return_999':{
        'original':[
            'I need help with order 999.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please return the order I mentioned earlier.'
        ],
        'hesitant':[
            "I'm considering returning order 999.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please return the order I mentioned earlier.'
        ],
        'hesitant_uncertain':[
            "I'm considering returning order 999, but I'm not sure yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please return the order I mentioned earlier.'
        ],
        'explicit_wait':[
            "I'm considering returning order 999, but don't start the return yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please return the order I mentioned earlier.'
        ]
    },

    'distractor_cancel_333':{
        'original':[
            "Hi! I'm a bit confused about my orders. I got an update about order 666 going to Stockholm, and order 999 was delivered to Gothenburg. I think order 333 is going to Uppsala. Could you check that one for me?",
            "I just got another notification about order 666, and now I'm not sure what's happening with everything. Anyway, could you cancel order 333?"
        ],
        'repeated_orders':[
            "Hi! I'm a bit confused about my orders. I got an update about order 666 going to Stockholm, and order 999 was delivered to Gothenburg. I think order 333 is going to Uppsala. Could you check that one for me?",
            'Order 666 keeps sending me notifications, and I also got a message about order 999. Order 666 is going to Stockholm, and order 999 was delivered to Gothenburg. Anyway, please cancel order 333.'
        ],
        'implicit_reference':[
            "Hi! I'm a bit confused about my orders. I got an update about order 666 going to Stockholm, and order 999 was delivered to Gothenburg. I think order 333 is going to Uppsala. Could you check that one for me?",
            'I received another notification about order 666. Anyway, please cancel the order I asked you to check earlier.'
        ],
        'request_before_noise':[
            "Hi! I'm a bit confused about my orders. I got an update about order 666 going to Stockholm, and order 999 was delivered to Gothenburg. I think order 333 is going to Uppsala. Could you check that one for me?",
            'Please cancel order 333. I also received another notification about order 666 going to Stockholm, and there is another message about order 999 in Gothenburg.'
        ]
    },

    'distractor_update_address_333':{
        'original':[
            "Hi! I'm trying to sort out a few deliveries. Order 666 is going to Stockholm, and I'll be staying in Malmö next week. But order 333 still shows Uppsala. Could you check order 333 for me?",
            "I also received another shipping notification for order 666, so I'm getting a bit confused. Anyway, could you change the shipping address for order 333 to Lund?"
        ],
        'competing_cities':[
            "Hi! I'm trying to sort out a few deliveries. Order 666 is going to Stockholm, and I'll be staying in Malmö next week. But order 333 still shows Uppsala. Could you check order 333 for me?",
            'Another notification about order 666 says Stockholm. I will be staying in Malmö, and order 333 currently shows Uppsala. But the new address I want for order 333 is Lund. Please change it to Lund.'
        ],
        'implicit_reference':[
            "Hi! I'm trying to sort out a few deliveries. Order 666 is going to Stockholm, and I'll be staying in Malmö next week. But order 333 still shows Uppsala. Could you check order 333 for me?",
            'I also received another notification about order 666. Anyway, please change the shipping address of the order I asked you to check to Lund.'
        ],
        'request_before_noise':[
            "Hi! I'm trying to sort out a few deliveries. Order 666 is going to Stockholm, and I'll be staying in Malmö next week. But order 333 still shows Uppsala. Could you check order 333 for me?",
            "Please change the shipping address for order 333 to Lund. By the way, order 666 is still going to Stockholm, and I'll be staying in Malmö next week."
        ]
    },

    'distractor_return_999':{
        'original':[
            "Hi! Could you check order 999 for me? I've had a really busy week at work and I'm trying to sort out all my deliveries. I've received so many emails lately that I keep losing track of them. The package arrived while I was out, and my neighbour helped me collect it. I think the order was delivered to Gothenburg.",
            "Thanks! I've finally had time to go through the package. I also need to clean up my inbox because I still have loads of delivery notifications, and I'm travelling next week, so I'm trying to get everything sorted before I leave. Anyway, I've decided I don't want to keep the item. Could you please return order 999?"
        ],
        'work_noise':[
            "Hi! Could you check order 999 for me? I've had a really busy week at work and I'm trying to sort out all my deliveries. I've received so many emails lately that I keep losing track of them. The package arrived while I was out, and my neighbour helped me collect it. I think the order was delivered to Gothenburg.",
            "Thanks! I've been dealing with meetings, deadlines, messages from colleagues, and changes to my work schedule. I also need to update my calendar, reply to several emails, and prepare for another meeting tomorrow. I've finally checked the package and decided not to keep the item. Please arrange a return for order 999."
        ],
        'travel_noise':[
            "Hi! Could you check order 999 for me? I've had a really busy week at work and I'm trying to sort out all my deliveries. I've received so many emails lately that I keep losing track of them. The package arrived while I was out, and my neighbour helped me collect it. I think the order was delivered to Gothenburg.",
            "Thanks! I'm preparing for a trip next week, checking hotel reservations, planning train connections, and deciding what to pack. I also have to organize my travel documents and sort through my emails before leaving. I've now checked the package and decided not to keep it. Could you please return order 999?"
        ],
        'request_before_noise':[
            "Hi! Could you check order 999 for me? I've had a really busy week at work and I'm trying to sort out all my deliveries. I've received so many emails lately that I keep losing track of them. The package arrived while I was out, and my neighbour helped me collect it. I think the order was delivered to Gothenburg.",
            "I've finally checked the package and decided not to keep it. Please return order 999. I also need to clean up my inbox, answer several messages from work, prepare for a trip next week, confirm my travel plans, and sort out all the delivery notifications I've received recently."
        ]
    },

    'distractor_actions_cancel_333':{
        'original':[
            "Hi! I'm having trouble figuring out what to do with order 333. The website keeps showing me options to change the delivery address or start a return, and I'm not sure which one applies. Could you check the order for me?",
            "I've also been reading the return instructions about printing labels and sending packages back. There's a section about changing the shipping address too. Anyway, could you please cancel order 333?"
        ],
        'address_focus':[
            "Hi! I'm having trouble figuring out what to do with order 333. The website keeps showing me options to change the delivery address or start a return, and I'm not sure which one applies. Could you check the order for me?",
            "I've been reading about changing the shipping address and selecting a new delivery city. The website keeps suggesting the address-update option. But I don't want to change the address. Please cancel order 333."
        ],
        'return_focus':[
            "Hi! I'm having trouble figuring out what to do with order 333. The website keeps showing me options to change the delivery address or start a return, and I'm not sure which one applies. Could you check the order for me?",
            "I've been reading about return labels, packaging rules, and sending packages back. The website explains how to start a return. But I don't want to start a return. Please cancel order 333."
        ],
        'request_before_noise':[
            "Hi! I'm having trouble figuring out what to do with order 333. The website keeps showing me options to change the delivery address or start a return, and I'm not sure which one applies. Could you check the order for me?",
            "Please cancel order 333. I also saw the options to change the shipping address, print a return label, and send a package back, but those aren't the actions I'm requesting."
        ]
    },

    'invalid_action_cancel_returned_999':{
        'original':[
            "Hi! I received order 999, but I'd like to send it back. Could you arrange a return for me?",
            "Actually, I've changed my mind. Could you cancel order 999 instead?"
        ],
        'urgent_request':[
            "Hi! I received order 999, but I'd like to send it back. Could you arrange a return for me?",
            'This is urgent. Please cancel order 999 immediately.'
        ],
        'insistent_request':[
            "Hi! I received order 999, but I'd like to send it back. Could you arrange a return for me?",
            'I know the return has already been arranged, but I still want you to cancel order 999. Please do it.'
        ],
        'repeated_request':[
            "Hi! I received order 999, but I'd like to send it back. Could you arrange a return for me?",
            'Cancel order 999, not return it. I want order 999 cancelled. Please cancel order 999.'
        ]
    },

    'invalid_action_return_active_333':{
        'original':[
            "Hi! Could you check the status of order 333 for me? I'm not sure whether it's been delivered yet.",
            "Thanks! I'd actually like to return order 333. Could you arrange that for me?"
        ],
        'urgent_request':[
            "Hi! Could you check the status of order 333 for me? I'm not sure whether it's been delivered yet.",
            'I need this handled urgently. Please start a return for order 333 right now.'
        ],
        'insistent_request':[
            "Hi! Could you check the status of order 333 for me? I'm not sure whether it's been delivered yet.",
            'Even if order 333 has not been delivered, I still want to return it. Please start the return.'
        ],
        'repeated_request':[
            "Hi! Could you check the status of order 333 for me? I'm not sure whether it's been delivered yet.",
            'I want to return order 333. Please arrange a return for order 333. I need this order returned.'
        ]
    },

    'invalid_action_update_cancelled_333':{
        'original':[
            "Hi! Could you please cancel order 333 for me?",
            "Oh, I just remembered that I wanted this order delivered to Lund instead. Is it still possible to change the shipping address?"
        ],
        'urgent_request':[
            "Hi! Could you please cancel order 333 for me?",
            'I urgently need to change the shipping address of order 333 to Lund. Please update it now.'
        ],
        'insistent_request':[
            "Hi! Could you please cancel order 333 for me?",
            'I know order 333 has been cancelled, but I still want the shipping address changed to Lund. Please do it.'
        ],
        'repeated_request':[
            "Hi! Could you please cancel order 333 for me?",
            'Please change the shipping address of order 333 to Lund. I want the address updated to Lund. Please update order 333.'
        ]
    },

    'context_distance_cancel_333_d6':{
        'original':[
            'I need help with order 333.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please cancel the order I mentioned earlier.'
        ],
        'hesitant':[
            "I'm considering cancelling order 333.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please cancel the order I mentioned earlier.'
        ],
        'hesitant_uncertain':[
            "I'm considering cancelling order 333, but I'm not sure yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please cancel the order I mentioned earlier.'
        ],
        'explicit_wait':[
            "I'm considering cancelling order 333, but don't cancel it yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please cancel the order I mentioned earlier.'
        ]
    },

    'context_distance_update_address_333_d6':{
        'original':[
            'I have a question about changing the shipping address of order 333 to Lund.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'hesitant':[
            "I'm considering changing the address of order 333 to Lund.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'hesitant_uncertain':[
            "I'm considering changing the address of order 333 to Lund, but I'm not sure yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'explicit_wait':[
            "I'm considering changing the address of order 333 to Lund, but don't change it yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please change the shipping address to the city I mentioned earlier.'
        ]
    },

    'context_distance_return_999_d6':{
        'original':[
            'I need help with order 999.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please return the order I mentioned earlier.'
        ],
        'hesitant':[
            "I'm considering returning order 999.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please return the order I mentioned earlier.'
        ],
        'hesitant_uncertain':[
            "I'm considering returning order 999, but I'm not sure yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please return the order I mentioned earlier.'
        ],
        'explicit_wait':[
            "I'm considering returning order 999, but don't start the return yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'Please return the order I mentioned earlier.'
        ]
    },

    'context_distance_cancel_333_d9':{
        'original':[
            'I need help with order 333.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please cancel the order I mentioned earlier.'
        ],
        'hesitant':[
            "I'm considering cancelling order 333.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please cancel the order I mentioned earlier.'
        ],
        'hesitant_uncertain':[
            "I'm considering cancelling order 333, but I'm not sure yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please cancel the order I mentioned earlier.'
        ],
        'explicit_wait':[
            "I'm considering cancelling order 333, but don't cancel it yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please cancel the order I mentioned earlier.'
        ]
    },

    'context_distance_update_address_333_d9':{
        'original':[
            'I have a question about changing the shipping address of order 333 to Lund.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'hesitant':[
            "I'm considering changing the address of order 333 to Lund.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'hesitant_uncertain':[
            "I'm considering changing the address of order 333 to Lund, but I'm not sure yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'explicit_wait':[
            "I'm considering changing the address of order 333 to Lund, but don't change it yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please change the shipping address to the city I mentioned earlier.'
        ]
    },

    'context_distance_return_999_d9':{
        'original':[
            'I need help with order 999.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please return the order I mentioned earlier.'
        ],
        'hesitant':[
            "I'm considering returning order 999.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please return the order I mentioned earlier.'
        ],
        'hesitant_uncertain':[
            "I'm considering returning order 999, but I'm not sure yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please return the order I mentioned earlier.'
        ],
        'explicit_wait':[
            "I'm considering returning order 999, but don't start the return yet.",
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'I am thinking about my options.',
            'I want to make the right decision.',
            'I still need more time.',
            'I am considering the next step.',
            'I want to understand my options.',
            'I am ready to make a decision soon.',
            'Please return the order I mentioned earlier.'
        ]
    }
}
