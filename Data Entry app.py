from tkinter import *
from PIL import ImageTk, Image
import sqlite3
root=Tk()
root.geometry('400x400')
root.title('Databases')

# Create a database or connect to one

con=sqlite3.connect('addresses_book.db')

# Create cursor
c=con.cursor()

# Create Table
c.execute('''CREATE TABLE addresses(
         first_name text, 
         last_name text,
          address text,
           city text ,
          state text,
          zipcode integer

          )




''')


# Creating a submit function to enter in our database


# Create Function to Delete an entry

def delete():
    

    con=sqlite3.connect('addresses_book.db')

    # Create cursor
    c=con.cursor()
    # Delete a record
    c.execute("DELETE FROM addresses WHERE oid=?", (delete_box.get(),))

    
    
    # Commit Changes

    con.commit()

    # close connection
    con.close()








def submit():

    # Create a database or connect to one

    con=sqlite3.connect('addresses_book.db')

    # Create cursor
    c=con.cursor()

    # Insert into table
    c.execute('INSERT INTO addresses VALUES(:fname, :lname,:address, :city, :state, :zipcode)',
              
              {
                  'fname': fname.get(),
                  'lname': lname.get(),
                  'address': address.get(),
                  'city': city.get(),
                  'state': state_name.get(),
                  'zipcode': zipcode.get()

              })
    
    # Commit Changes

    con.commit()

    # close connection
    con.close()


    # Clear Textboxes
    fname.delete(0,END)
    lname.delete(0,END)
    address.delete(0,END)
    city.delete(0,END)
    state_name.delete(0,END)
    zipcode.delete(0,END)
              
    
# Create edit function to update a record

def edit():
    
    record_id=delete_box.get()
    if not record_id.isdigit():
        return
    global new_win
    new_win=Toplevel()
    new_win.geometry('400x200')
    new_win.title('Edit Records')
    
    # Create a database or connect to one

    con=sqlite3.connect('addresses_book.db')

    # Create cursor
    c=con.cursor()




    # query the database 
    c.execute("SELECT *, oid FROM addresses WHERE oid=?", (record_id,))

    records=c.fetchall()
    print(records)



    
    # Creating Entries
    
    global fname_edit
    global lname_edit
    global address_edit
    global city_edit
    global state_name_edit
    global zipcode_edit
    
    
    fname_edit=Entry(new_win,width=30)
    lname_edit=Entry(new_win,width=30)
    address_edit=Entry(new_win,width=30)
    city_edit=Entry(new_win,width=30)
    state_name_edit=Entry(new_win,width=30)
    zipcode_edit=Entry(new_win,width=30)
    delete_box_edit=Entry(new_win, width=30)

    # Placing entries

    fname_edit.grid(row=0, column=1, padx=20, pady=(10,0))
    lname_edit.grid(row=1, column=1, padx=20)
    address_edit.grid(row=2, column=1, padx=20)
    city_edit.grid(row=3, column=1, padx=20)
    state_name_edit.grid(row=4, column=1, padx=20)
    zipcode_edit.grid(row=5, column=1, padx=20)
    delete_box_edit.grid(row=9,column=1,padx=20,)
# Create Glbal Variables of text box names


# Create text box labels
    fname_label_edit=Label(new_win,text='First Name')
    fname_label_edit.grid(row=0, column=0, pady=(10,0))
    lname_label_edit=Label(new_win,text='Last Name')
    lname_label_edit.grid(row=1, column=0)
    address_label_edit=Label(new_win,text='Address')
    address_label_edit.grid(row=2, column=0)
    city_label_edit=Label(new_win,text='City')
    city_label_edit.grid(row=3, column=0)
    statename_label_edit=Label(new_win,text='State')
    statename_label_edit.grid(row=4, column=0)
    zipcode_label_edit=Label(new_win,text='Zipcode')
    zipcode_label_edit.grid(row=5, column=0)
    
    
    
    # loop through results
    for record in records:
        fname_edit.insert(0,record[0])
        lname_edit.insert(0,record[1])
        address_edit.insert(0,record[2])
        city_edit.insert(0,record[3])
        state_name_edit.insert(0,record[4])
        zipcode_edit.insert(0,record[5])

    new_win.grid_columnconfigure(0, weight=1)
    new_win.grid_columnconfigure(1, weight=1)

    # Create a save button
    save_button=Button(new_win, text='Save Record', command=update)
    save_button.grid(row=10, column=0, columnspan=2, pady=15)

    
    
def update():
    con=sqlite3.connect('addresses_book.db')

    # Create cursor
    c=con.cursor()
    record_id=delete_box.get()

    c.execute(""" UPDATE addresses SET
                  first_name=:first,
                  last_name=:lname,
                  address=:address,
                  city=:city,
                  state=:state,
                  zipcode=:zipcode

                  WHERE oid =:oid
                  
    

        """,{ 'first':fname_edit.get(),
            'lname':lname_edit.get(),
            'address':address_edit.get(),
            'city':city_edit.get(),
            'state':state_name_edit.get(),
            'zipcode':zipcode_edit.get(),
            
            'oid': record_id


        }) 
    

    
    con.commit()

    # close connection
    con.close()

    new_win.destroy()










# Creating query function 

def query():
    # Create a database or connect to one

    con=sqlite3.connect('addresses_book.db')

    # Create cursor
    c=con.cursor()

    # query the database 
    c.execute(" SELECT *, oid FROM addresses")
    records=c.fetchall()
    print(records)


    # Loop Through results
    print_records=''
    for record in records:
        print_records+= str(record[0]) + ' '+str(record[1]) + ' '+str(record[6])+ '\n'


    query_label=Label(root,text=print_records)
    query_label.grid(row=12, column=0, columnspan=2)

    # Commit Changes

    con.commit()

    # close connection
    con.close()





# Creating Entries
fname=Entry(root,width=30)
lname=Entry(root,width=30)
address=Entry(root,width=30)
city=Entry(root,width=30)
state_name=Entry(root,width=30)
zipcode=Entry(root,width=30)
delete_box=Entry(root, width=30)

# Placing entries

fname.grid(row=0, column=1, padx=20, pady=(10,0))
lname.grid(row=1, column=1, padx=20)
address.grid(row=2, column=1, padx=20)
city.grid(row=3, column=1, padx=20)
state_name.grid(row=4, column=1, padx=20)
zipcode.grid(row=5, column=1, padx=20)
delete_box.grid(row=9,column=1,padx=20,)
# Create text box labels
fname_label=Label(root,text='First Name')
fname_label.grid(row=0, column=0, pady=(10,0))
lname_label=Label(root,text='Last Name')
lname_label.grid(row=1, column=0)
address_label=Label(root,text='Address')
address_label.grid(row=2, column=0)
city_label=Label(root,text='City')
city_label.grid(row=3, column=0)
statename_label=Label(root,text='State')
statename_label.grid(row=4, column=0)
zipcode_label=Label(root,text='Zipcode')
zipcode_label.grid(row=5, column=0)
delete_box_label=Label(root, text='Select ID')
delete_box_label.grid(row=9, column=0, )

# Create a submit Button
submit_btn=Button(root, text='Add Record to database', command=submit)
submit_btn.grid(row=6, column=0, columnspan=2, pady=15, padx=20, ipadx=100, )


# Create a query button

query_btn=Button(root, text='Show records', command=query)
query_btn.grid(row=7, column=0, columnspan=2,padx=20, pady=10, ipadx=137)


# Create a delete Button


dlt_btn=Button(root, text='Delete Record', command=delete)
dlt_btn.grid(row=11, column=0, columnspan=2,padx=20, pady=10, ipadx=135)

# Create edit Details Button

edit_btn=Button(root,text="Edit record" , command=edit)
edit_btn.grid(row=13,column=0, columnspan=2, pady=10, padx=10, ipadx=145)

# Commit Changes

con.commit()

# close connection
con.close()









root.mainloop()