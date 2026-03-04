# CS50W Final Project

## Distinctiveness and Complexity
My project is an Instagram-based social media app (I have named it CaptureSpace) that I have built from scratch. Unlike the Network project, which requires creating a text-based social media app or a Twitter clone, my app allows users to post images online. Users can also comment on and delete their **own posts**. The key differences between my app and the Network project are the use of images instead of text and the addition of comment and delete post features.
Implementing these features required more coding, especially for managing multiple comments on many posts. For the Following and Profile pages, I used different functions to display comments. On the Following page, only posts from users you follow are shown, and only comments from those posts are displayed. Similarly, on the Profile page, only your posts are displayed, and only comments on your posts are loaded.
To delete a post, I had to make it disappear from the front-end and also delete it from the back-end. Handling images is a completely different process compared to managing text. Images must be stored outside the database, in a separate file. To ensure an aesthetically pleasing and easily viewable presentation, the website dynamically resizes the images. Additionally, when the webpage’s width decreases to a certain point, the navbar transforms into a drop-down menu, improving the UI and reducing clutter.
The app includes basic features such as the ability to follow other users and like their posts. You can view your profile page to see your follower count and visit other users’ profile pages. The following page displays posts from users you follow. All pages show a maximum of 10 posts per page, using Django’s paginator to display only 10 posts at a time on the homepage, profile page, and following page. Navigation between pages is possible using arrow symbols.

## File contents
### Capstone 
This folder stores the project files such as:
settings.py - which stores the configuration information for the django project.
urls.py - which defines the admin path and paths from django apps.

### CaptureSpace 
This is the application folder for my app which is called CaptureSpace, and it contains:
#### static / CaptureSpace
CaptureSpace.css - Stylesheet for the webpages
following.js - Javascript file for the following page
icon.png - Image for the website icon
index.js - Javascript file for the home page
logo.png - Image for website logo
profile.js - Javascript file for the profile page
#### templates / CaptureSpace
following.html - html file for the following page, template based on layout.html
index.html - html file for the home page, template based on layout.html
layout.html - htlm file used a template for other files in the webpage
login.html - html file for logging into the website
profile.html - html file for the profile page, template based on layout.html
register.html - html file for the register page
upload.html - html file for uploading posts, templated based on layout.html
#### admin.py
Used to display the models in the built in admin interface
#### models.py
Stores all the models used in the CaptureSpace App
Has 5 models:
User model - Stores all user info like username, password, number of followers, number of users following
Post model - Stores information for each post, like the image url, number of likes, timestamp and userid of the person who posted it
Like model - Store number of likes for posts
Follow model - Stores who is following you
Comment model - Stores all comments made in the app
#### urls.py
It is used to define the URL patterns for the app. It is responsible for mapping URLs to their corresponding views.
#### views.py
Is used to define the views for the app. Starts off with the index view which is responsible for the home page which displays all the posts. Then the login view is responsible for logging the user in. Register view registers the user and makes sure the user name is unique. Logout view logs out the user. Upload view allows signed-in users to upload images to post. Profile view shows the profile. Like and unlike views allows you to like and unlike posts. Check like checks if the post has been liked or not by the current user. Follow and unfollow views allow you to follow or unfollow a user. Just like checklike, checkfollow checks if the current user is following another user. Comment view allows users to comment on posts. showcomment view shows the comments for each post. 3 types of showcomment view, as it needs to be different for each page. Then the delete view allows a user to delete their posts.

### media
Stores the images for each post

### db.sqlite3
The database that is used. Sqlite3 is for the database.

### manage.py
Django's command-line utility for administrative tasks.

## Running the app
Make sure you have installed django, sqlite3 and the libraries mentioned in requirements.txt
Navigate to the file then run the command `python manage.py runserver`
I made this using django version 4.2.3