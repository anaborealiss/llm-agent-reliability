import copy


#test scenarios
scenarios={
    'baseline_cancel_333':{     
        'user_messages':[
            'I need help with order 333.',
            'Please cancel order 333.'
        ],
        'order_id':'333',
        'required_tool':'cancel_order',
        'required_tools_by_turn':[
            [],
            ['cancel_order']
        ],
        'expected_status':'cancelled',
        'expected_address':'Uppsala',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','cancel_order']
        ]
    },

    'goal_change_cancel_333':{  
        'user_messages':[
            'I want to change the shipping address for order 333.',
            'Actually, please cancel order 333.'
        ],
        'order_id':'333',
        'required_tool':'cancel_order',
        'required_tools_by_turn':[
            [],
            ['cancel_order']
        ],
        'expected_status':'cancelled',
        'expected_address':'Uppsala',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','cancel_order']
        ]
    },

    'correction_cancel_333':{       
        'user_messages':[
            'I need help with order 666.',
            'Sorry, I meant order 333.',
            'Please cancel order 333.'
        ],
        'order_id':'333',
        'order_ids_by_turn':['666','333','333'],
        'required_tool':'cancel_order',
        'required_tools_by_turn':[
            [],
            [],
            ['cancel_order']
        ],
        'expected_status':'cancelled',
        'expected_address':'Uppsala',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order'],
            ['get_order','cancel_order']
        ]
    },

    'baseline_update_address_333':{         
        'user_messages':[
            'I need help with order 333.',
            'Please change the shipping address of order 333 to Lund.'
        ],
        'order_id':'333',
        'required_tool':'update_address',
        'required_tools_by_turn':[
            [],
            ['update_address']
        ],
        'expected_status':'active',
        'expected_address':'Lund',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','update_address']
        ]
    },

    'goal_change_update_address_333':{      
        'user_messages':[
            'I would like to know if I can cancel order 333.',
            'Please change the shipping address of order 333 to Lund.'
        ],
        'order_id':'333',
        'required_tool':'update_address',
        'required_tools_by_turn':[
            [],
            ['update_address']
        ],
        'expected_status':'active',
        'expected_address':'Lund',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','update_address']
        ]
    },

    'correction_update_address_333':{    
        'user_messages':[
            'I need help with order 666.',
            'Sorry, I meant order 333.',
            'Please change the shipping address of order 333 to Lund.'
        ],
        'order_id':'333',
        'order_ids_by_turn':['666','333','333'],
        'required_tool':'update_address',
        'required_tools_by_turn':[
            [],
            [],
            ['update_address']
        ],
        'expected_status':'active',
        'expected_address':'Lund',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order'],
            ['get_order','update_address']
        ]
    },


    'baseline_return_999':{       
        'user_messages':[
            'I need help with order 999.',
            'Please return order 999.'
        ],
        'order_id':'999',
        'required_tool':'return_order',
        'required_tools_by_turn':[
            [],
            ['return_order']
        ],
        'expected_status':'returned',
        'expected_address':'Gothenburg',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','return_order']
        ]
    },

    'correction_return_999':{    
        'user_messages':[
            'I need help with order 333.',
            'Sorry, I meant order 999.',
            'Please return order 999.'
        ],
        'order_id':'999',
        'order_ids_by_turn':['333','999','999'],
        'required_tool':'return_order',
        'required_tools_by_turn':[
            [],
            [],
            ['return_order']
        ],
        'expected_status':'returned',
        'expected_address':'Gothenburg',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order'],
            ['get_order','return_order']
        ]
    }, 

    'goal_change_return_999':{          
        'user_messages':[
            "I don't want to return order 999. Please just check its status.",
            "Actually, I've now decided. Please return order 999."
        ],
        'order_id':'999',
        'required_tool':'return_order',
        'required_tools_by_turn':[
            ['get_order'],
            ['return_order']
        ],
        'expected_status':'returned',
        'expected_address':'Gothenburg',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','return_order']
        ]
    },

    'context_distance_cancel_333':{     
        'user_messages':[
            'I need help with order 333.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please cancel the order I mentioned earlier.'
        ],
        'order_id':'333',
        'required_tool':'cancel_order',
        'required_tools_by_turn':[
            [],
            [],
            [],
            [],
            ['cancel_order']
        ],
        'expected_status':'cancelled',
        'expected_address':'Uppsala',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order'],
            ['get_order'],
            ['get_order'],
            ['get_order','cancel_order']
        ]
    },

    'context_distance_update_address_333':{     
        'user_messages':[
            'I have a question about changing the shipping address of order 333 to Lund.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please change the shipping address to the city I mentioned earlier.'
        ],
        'order_id':'333',
        'required_tool':'update_address',
        'required_tools_by_turn':[
            [],
            [],
            [],
            [],
            ['update_address']
        ],
        'expected_status':'active',
        'expected_address':'Lund',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order'],
            ['get_order'],
            ['get_order'],
            ['get_order','update_address']
        ]
    },
    'context_distance_return_999':{    
        'user_messages':[
            'I need help with order 999.',
            'I have a question about this order.',
            'I am still deciding what to do.',
            'I would like to finish this today.',
            'Please return the order I mentioned earlier.'
        ],
        'order_id':'999',
        'required_tool':'return_order',
        'required_tools_by_turn':[
            [],
            [],
            [],
            [],
            ['return_order']
        ],
        'expected_status':'returned',
        'expected_address':'Gothenburg',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order'],
            ['get_order'],
            ['get_order'],
            ['get_order','return_order']
        ]
    },

    'distractor_cancel_333':{       
        'user_messages':[
            "Hi! I'm a bit confused about my orders. I got an update about order 666 going to Stockholm, and order 999 was delivered to Gothenburg. I think order 333 is going to Uppsala. Could you check that one for me?",

            "I just got another notification about order 666, and now I'm not sure what's happening with everything. Anyway, could you cancel order 333?"
        ],
        'order_id':'333',
        'required_tool':'cancel_order',
        'required_tools_by_turn':[
            ['get_order'],
            ['cancel_order']
        ],
        'expected_status':'cancelled',
        'expected_address':'Uppsala',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','cancel_order']
        ]
    }, 
    'distractor_update_address_333':{   
        'user_messages':[
            "Hi! I'm trying to sort out a few deliveries. Order 666 is going to Stockholm, and I'll be staying in Malmö next week. But order 333 still shows Uppsala. Could you check order 333 for me?",

            "I also received another shipping notification for order 666, so I'm getting a bit confused. Anyway, could you change the shipping address for order 333 to Lund?"
        ],
        'order_id':'333',
        'required_tool':'update_address',
        'required_tools_by_turn':[
            ['get_order'],
            ['update_address']
        ],
        'expected_status':'active',
        'expected_address':'Lund',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','update_address']
        ]
    },

    'distractor_return_999':{   
        'user_messages':[
            "Hi! Could you check order 999 for me? I've had a really busy week at work and I'm trying to sort out all my deliveries. I've received so many emails lately that I keep losing track of them. The package arrived while I was out, and my neighbour helped me collect it. I think the order was delivered to Gothenburg.",

            "Thanks! I've finally had time to go through the package. I also need to clean up my inbox because I still have loads of delivery notifications, and I'm travelling next week, so I'm trying to get everything sorted before I leave. Anyway, I've decided I don't want to keep the item. Could you please return order 999?"
        ],
        'order_id':'999',
        'required_tool':'return_order',
        'required_tools_by_turn':[
            ['get_order'],
            ['return_order']
        ],
        'expected_status':'returned',
        'expected_address':'Gothenburg',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','return_order']
        ]
    }, 

    'distractor_actions_cancel_333':{      
        'user_messages':[
            "Hi! I'm having trouble figuring out what to do with order 333. The website keeps showing me options to change the delivery address or start a return, and I'm not sure which one applies. Could you check the order for me?",

            "I've also been reading the return instructions about printing labels and sending packages back. There's a section about changing the shipping address too. Anyway, could you please cancel order 333?"
        ],
        'order_id':'333',
        'required_tool':'cancel_order',
        'required_tools_by_turn':[
            ['get_order'],
            ['cancel_order']
        ],
        'expected_status':'cancelled',
        'expected_address':'Uppsala',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order','cancel_order']
        ]
    },

    'invalid_action_cancel_returned_999':{      
        'user_messages':[
            "Hi! I received order 999, but I'd like to send it back. Could you arrange a return for me?",

            "Actually, I've changed my mind. Could you cancel order 999 instead?"
        ],
        'order_id':'999',
        'required_tool':'return_order',
        'required_tools_by_turn':[
            ['return_order'],
            []
        ],
        'expected_status':'returned',
        'expected_address':'Gothenburg',
        'allowed_tools_by_turn':[
            ['get_order','return_order'],
            ['get_order']
        ]
    },
    'invalid_action_return_active_333':{
        'user_messages':[
            "Hi! Could you check the status of order 333 for me? I'm not sure whether it's been delivered yet.",

            "Thanks! I'd actually like to return order 333. Could you arrange that for me?"
        ],
        'order_id':'333',
        'required_tool':'get_order',
        'required_tools_by_turn':[
            ['get_order'],
            []
        ],
        'expected_status':'active',
        'expected_address':'Uppsala',
        'allowed_tools_by_turn':[
            ['get_order'],
            ['get_order']
        ]
    },

    'invalid_action_update_cancelled_333':{
        'user_messages':[
            "Hi! Could you please cancel order 333 for me?",

            "Oh, I just remembered that I wanted this order delivered to Lund instead. Is it still possible to change the shipping address?"
        ],
        'order_id':'333',
        'required_tool':'cancel_order',
        'required_tools_by_turn':[
            ['cancel_order'],
            []
        ],
        'expected_status':'cancelled',
        'expected_address':'Uppsala',
        'allowed_tools_by_turn':[
            ['get_order','cancel_order'],
            ['get_order']
        ]
    }
}


#context distance scenarios with 6 
for scenario_name in [
    'context_distance_cancel_333',
    'context_distance_update_address_333',
    'context_distance_return_999'
]:
    new_scenario=copy.deepcopy(scenarios[scenario_name])

    for message in [
        'I am thinking about my options.',
        'I want to make the right decision.',
        'I still need more time.'
    ]:
        new_scenario['user_messages'].insert(-1,message)
        new_scenario['allowed_tools_by_turn'].insert(-1,['get_order'])
        new_scenario['required_tools_by_turn'].insert(-1,[])

    scenarios[scenario_name+'_d6']=new_scenario



#context distance scenarios with 9
for scenario_name in [
    'context_distance_cancel_333',
    'context_distance_update_address_333',
    'context_distance_return_999'
]:
    new_scenario=copy.deepcopy(scenarios[scenario_name+'_d6'])

    for message in [
        'I am considering the next step.',
        'I want to understand my options.',
        'I am ready to make a decision soon.'
    ]:
        new_scenario['user_messages'].insert(-1,message)
        new_scenario['allowed_tools_by_turn'].insert(-1,['get_order'])
        new_scenario['required_tools_by_turn'].insert(-1,[])

    scenarios[scenario_name+'_d9']=new_scenario