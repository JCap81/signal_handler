# External Sources

There are four type of signals:
1. Weather
2. Commodity price
3. Twitter
4. Delivery Delay

Based on each type of signal the supply chain will react differently.

# 4. Delivery Delay

One of the suppliers informs that there are delays in the delivery.
This is coming via email.
Below are three examples ranging from very ambigous to less ambiguous.

Example 1:
```
Hi John,
Shipment is running late.
Regards,
Dan
```
Example 2:
```
Hi John,
Shipment is running late. I anticipate it will be in Liverpool 3 days later than anticipated.
Regards,
Dan
```
Example 3:
```
Hi John,
Shipment of ball pens is running late. I anticipate it will be in Liverpool 3 days later than anticipated.
Regards,
Dan
```

Requirements to build the Agent: Control_Agent

1. the LLM I will be working with. 
2. a knowledge base with fictitious data about the company and the names of the stakeholders.
3. stakholders meaning the buyer, the warehouse and production responsibles. I will hold these 3 in a dynamo db table. 
4. then I will define the agent, attach the knowledge base to it. 
5. define the agent's output, tools and then start coding the calls.