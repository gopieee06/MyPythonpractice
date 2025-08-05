import os
bidder_data = {}
end_of_bid = False
def find_the_winner(bidder_datails):
    height_bid=0
    winner =" "
    for bidder in bidder_data:
        bidding_price = bidder_datails[bidder]
        if bidding_price > height_bid:
            height_bid = bidding_price
            winner = bidder
    print(bidder_datails)
    print(f"The winner is {winner}, With bid price of {height_bid}")
while not end_of_bid:
    name = input("Enter Your Name: ")
    price = int(input("Enter Your Bid Price: "))
    bidder_data[name] = price
    more_bidders = input("Are there is more bidders? \nType 'Yes' or 'no': ").lower()
    if more_bidders == 'no':
        end_of_bid = True
        find_the_winner(bidder_data)
    elif more_bidders == 'yes':
        os.system('cls')
    else:
        end_of_bid = True
        print("Wrong input!!!")