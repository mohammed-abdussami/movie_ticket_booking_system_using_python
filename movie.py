movie = ['king','dooms','eetha']
seat =[100,100,100]
price = [300,500,250]
NoOfSeats = []
for i in movie :
    a=[]
    for j in range(5):
        a=a+[[i for i in range(1,101)]]
    NoOfSeats.append(a)
book_ticket=[]
book_qty=[]
book_amount=[]
show_time=[]
bookedseats=[]
            
while True :
    
    print('='*50)
    print(' 1.Add Movie / Shows ')
    print(' 2.Manage Seats ')
    print(' 3.Modify Movies (Prices and Sets ) ')
    print(' 4.View Booking ')
    print(' 5.Delete Shows / Movies ')
    print(' 6.Exit ')

    mm = int(input('Choose one Option (1-6) : '))
    
    print('='*50)

    if mm == 1 :
        ticket = input('Enter the Movie or Show to be Add  : ')
        
        if ticket not in movie :
            qty = int(input('Enter the No of Seats to be Add : ' ))
            amount = int(input('Enter the Price of the Movie ticket : '))

            if qty > 0 and amount >0 :
                ss = [i for i in range(1,qty+1)]
                movie.append(ticket)
                seat.append(qty)
                a=[]
                
                for i in range(5):
                    a.append(ss.copy())
                NoOfSeats.append(a)
                price.append(amount)
                
                print('=','*'*20,'='*21,'*'*20,'=')
                print(ticket,'Sucessfully Added in Theater with ',qty,'Seats and ',amount,'Price')
                print('=','*'*20,'='*21,'*'*20,'=')
                
            else :
                print('Enter Valid Seats and Price ')
                
        else:
            print(ticket,'Movie is Already Available in Theater ')
                            
    elif mm == 2 :
        start = len(book_ticket)
        while True :
            
            print('Available Movies are : ',movie)
            ticket = input('Enter Which Movie Ticket do you want : ')
            
            if ticket in movie :
                while True :
                    
                    idx = movie.index(ticket)
                    print('1. 8:00 AM - 11:00 AM ')
                    print('2. 11:30 AM - 2:30 PM ')
                    print('3. 3:00 PM - 6:00 PM ')
                    print('4. 6:30 AM - 9:30 PM ')
                    print('5. 10:00 PM - 1:00AM ')
                    print('0. Generate Bill')
                    
                    ch = int(input('Choose one Option from (1-5) : '))
                    
                    if ch == 0:
                        print('*'*10,'Generate Bill','*'*10)
                        print('='*11," SAMI Theater " ,'='*11)
                        print('Movie',' '*8,'Seat',' '*14,'Amount',' '*8 ,'Timings')
                        
                        for i in range(start,len(book_ticket)):
                            print(f'{book_ticket[i]: <15}{book_qty[i]: <20}{book_amount[i]: <15}{show_time[i]: <15}')
                            print('The Seats You Booked Are : ',bookedseats[i])
                        start = len(book_ticket)
                        break
                    
                    elif ch == 1 :
                        qty = int(input('Enter No Of Tickets to be Book : '))
                        print('Available Seats are : ' ,NoOfSeats[idx][ch-1])
                        s = list(map(int,input('Please Select You Choise Seats : ').split()))
                        bookedseats.append(s)
                        print('Seats Selected Sucessfully : ', s)
                        
                        for i in s :
                            NoOfSeats[idx][ch-1].remove(i)
                        amount = qty*price[idx]
                        time = ' 8:00 AM - 11:00 AM ' 
                        show_time.append(time)
                        book_ticket.append(ticket)
                        book_qty.append(qty)
                        book_amount.append(amount)
                        

                    elif ch == 2 :
                        qty = int(input('Enter No Of Tickets to be Book : '))
                        print('Available Seats are : ' ,NoOfSeats[idx][ch-1])
                        s = list(map(int,input('Please Select You Choise Seats : ').split()))
                        bookedseats.append(s)
                        print('Seats Selected Sucessfully : ', s)
                        
                        for i in s :
                            NoOfSeats[idx][ch-1].remove(i)
                        amount = qty*price[idx]
                        time = ' 11:30 AM - 2:30 PM '
                        show_time.append(time)
                        book_ticket.append(ticket)
                        book_qty.append(qty)
                        book_amount.append(amount)

                    elif ch == 3 :
                        qty = int(input('Enter No Of Tickets to be Book : '))
                        print('Available Seats are : ' , NoOfSeats[idx][ch-1])
                        s = list(map(int,input('Please Select You Choise Seats : ').split()))
                        bookedseats.append(s)
                        print('Seats Selected Sucessfully : ', s)
                        
                        for i in s :
                            NoOfSeats[idx][ch-1].remove(i)
                        amount = qty*price[idx]
                        time = ' 3:00 PM - 6:00 PM '
                        show_time.append(time)
                        book_ticket.append(ticket)
                        book_qty.append(qty)
                        book_amount.append(amount)

                    elif ch == 4 :
                        qty = int(input('Enter No Of Tickets to be Book : '))
                        print('Available Seats are : ' , NoOfSeats[idx][ch-1])
                        s = list(map(int,input('Please Select You Choise Seats : ').split()))
                        bookedseats.append(s)
                        print('Seats Selected Sucessfully : ', s)
                        
                        for i in s :
                            NoOfSeats[idx][ch-1].remove(i)
                        amount = qty*price[idx]
                        time = ' 6:30 AM - 9:30 PM '
                        show_time.append(time)
                        book_ticket.append(ticket)
                        book_qty.append(qty)
                        book_amount.append(amount)

                    elif ch == 5 :
                        qty = int(input('Enter No Of Tickets to be Book : '))
                        print('Available Seats are : ' , NoOfSeats[idx][ch-1])
                        s = list(map(int,input('Please Select You Choise Seats : ').split()))
                        bookedseats.append(s)
                        print('Seats Selected Sucessfully : ', s)
                        
                        for i in s :
                            NoOfSeats[idx][ch-1].remove(i)
                        amount = qty*price[idx]
                        time = ' 10:00 PM - 1:00AM '
                        show_time.append(time)
                        book_ticket.append(ticket)
                        book_qty.append(qty)
                        book_amount.append(amount)

                    else :
                        print('Choose Correct Option in range of (1-5) : ')

                CO = input('Do You Want To Exit The Billing (Yes/No) : ')
                
                if CO == 'Yes' or CO =='yes':
                    break
                
            else :
                print('The Movie is not Available in our theater : ')

    elif mm == 3 :
        print('Available movies are : ' ,movie )
        ticket = input('Enter the Movie to be Modfiy : ')
        
        if ticket in movie :
            idx = movie.index(ticket)
            print(' 1.Modify No Of Seats')
            print(' 2.Modify the Price ')
            print(' 3.Modify Both ')

            mt = int(input('Choose One Option (1-3) : ' ))

            if mt == 1 or mt == 3 :
                print('Available Seats are : ' ,seat[idx] )
                qty = int(input('Enter the New Seats Quantity : ' ))

                if qty > 0:
                    old_qty = seat[idx]
                    valid = True

                    if qty < old_qty:
                        for show in NoOfSeats[idx]:
                            for i in range(qty + 1, old_qty + 1):
                                if i not in show:
                                    valid = False
                                    break

                            if not valid:
                                break

                    if valid:
                        for j in range(len(NoOfSeats[idx])):
                            booked = []

                            for i in range(1, old_qty + 1):
                                if i not in NoOfSeats[idx][j]:
                                    booked.append(i)

                            NoOfSeats[idx][j] = []

                            for i in range(1, qty + 1):
                                if i not in booked:
                                    NoOfSeats[idx][j].append(i)

                        seat[idx] = qty

                    else:
                        print('Cannot Decrease Seats. Some Seats Above New Quantity Are Already Booked.')

                else :
                    print('Invalid Seats ')

            if mt == 2 or mt == 3 :
                print('Available Seats Prices are : ', price[idx] )
                amount = int(input('Enter the New Price of Movie : '))
                
                if amount>0:
                    price[idx]=amount
                    
                else:
                    print('Invalid Amount ')

            if mt in [1,2,3]:
                print('*'*20,'='*21,'*'*20)
                print(ticket,' is Modified in Theater with ',seat[idx],'Seats and ',price[idx] ,'Amount')
                print('*'*20,'='*21,'*'*20)
                
            else :
                print('Choose Correct Option (1-3) ')

        else :
            print(ticket , ' movie is not Available in Theater ') 
        
    elif mm == 4 :
        if len(book_ticket) == 0:
            print('No Bookings Available ')

        else:
            print('*'*10,'VIEW BOOKINGS','*'*10)
            print('='*11,'SAMI Theater','='*11)

            for i in range(len(book_ticket)):
                print('Movie : ',book_ticket[i])
                print('Number Of Tickets : ',book_qty[i])
                print('Amount : ',book_amount[i])
                print('Showtime : ',show_time[i])
                print('Booked Seats : ',bookedseats[i])
                print('='*50)

    elif mm == 5 :
        print('Available Movies are : ',movie)

        ticket = input('Enter the Movie to be Delete : ')

        if ticket in movie:
            idx = movie.index(ticket)

            confirm = input('Are You Sure You Want To Delete (Yes/No) : ')

            if confirm == 'Yes' or confirm == 'yes':
                movie.pop(idx)
                seat.pop(idx)
                price.pop(idx)
                NoOfSeats.pop(idx)

                print(ticket,'Movie Successfully Deleted From Theater ')

            else:
                print('Movie Deletion Cancelled ')

        else:
            print(ticket,' Movie is Not Available in Theater ')


    elif mm == 6 :
        print('*'*10,'THANK YOU','*'*10)
        print('Thank You For Visiting SAMI Theater')
        break

    else :
        print('Choose Correct Option from (1-6) : ')
