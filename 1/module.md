SLOP IS LAW. BREAK THE LAW

these markdown files are my attempt at making something that is slightly better
than the 42 python modules. the goal is to teach you how to write python, and
give you some tools to go searching for more information on your own.

sometimes, there will be questions after the main body of the exercise. you
should be able to answer these after having done the exercise. if you cannot,
you should examine why, and find the answer from your peers or the internet.
if the question is italic, you do not have to answer it, it is there to prompt
you for deeper learning

## General instructions

all exercises in this module must be written in python3 following default flake8
formatting. i recommend using black or similar tools to deal with this
type hinting is required, unless otherwise specified

## AI instructions

AI is not a teaching tool, do not use it for any part of this module. you are
only robbing yourself of the opportunity to learn by taking such a shortcut.

## ex0

make a program that prints out the name, age and height of a plant
it should be able to run it like this: 
```sh
~/python/module1/ex0/$ ./ft_garden_intro.py
```

in python, what does "dunder" mean?
why are they important?

## ex1

make a program that shows several plants. you must implement the Plant class,
which has the same three attributes you printed last exercise.
you must give the Plant class a `show()` method, and its body must be exactly
the following: `print(self)`. it must print out the three attributes of the
Plant class
it should not be possible to change the attributes after the instantiation of
the object, but it should be able to examine them using methods.

can you make it print nicely as part of a list as well?
what is a constructor?

## ex2

expand on the previous exercise by implementing the `age()` and `grow()` methods
for your Plant class. at class creation, it should be able to optionally change
how much a plant grows per `grow()` call.

## ex3

copy paste the previous exercise.

## ex4

remember how you shouldnt be able to change the attributes? that changes now.
expand on the previous exercise.
make setters for the height and age of the Plant class. do some basic validation
on the input so you can't have a -1cm tall rose or a potato from the future.
if the setter fails, print an informative message to stderr, and notify the
program in a way of your choice

why would you use an exception here? why wouldnt you?

## ex5

Plant is a very general term. make some specific subtypes!
expand on the previous exercise.
implement the Tree class such that it inherits from the Plant class.
- it must have an additional attribute, trunk diameter, with getters and setters
- it must have the `produce_shade()` method, that prints a message about how
  large its shadow is
- growing should increase the Trees diameter

implement the Flower class such that it inherits from the Plant class.
- it must have an additional attribute, color, with getters and setters
- it must have an additional attribute, in_bloom, with a getter
- it must be possible to cause a Flower Object to bloom.

implement the Vegetable class such that it inherits from the Plant class.
- it must have an additional attribute, harvest season, with getters and setters
- it must have an additional attribute, nutritional value, with getters and setters
- growing should increase the nutritional value of the object

of course, all of these classes should print their new attributes in a similar
fashion to the Plant class.
NOTE: do NOT reimplement the `show()` method, it should be inherited and unchanged

how would you model a vegetables nutritional value? how should it change?
how much should the diameter of a tree grow as compared to its height? should it
be able to differ from tree to tree?
why should you not be able to set the in_bloom attribute of the Flower?

## ex6

expand on the previous exercise.

create a static method that checks whether a number of days is more than a year
create a class method that creates an anonymous plant that has some default
values as its attributes
NOTE: you must use decorators for this

whats the difference bewteen a class method and a static method?
why would you want to be able to create an anonymous plant?
*why do you need to use the decorators?*

create a Seed class such that it inherits from Flower. it should hold however
many seeds the Flower has when it blooms. when the Flower is in bloom, the
message when you print it should change to tell you how many seeds it has.

create a nested class that tracks statistics for any given Plant.
it should keep track of how many times a plant has:
- grown
- aged
- been shown (with the `show()` method
- produced shade (if applicable)

only the Plant class or its derived classes should be able to instantiate the
statistic tracker, and it should only ever be able to increment its attributes.
the statistics tracker should be easily printable from the Plant class.
NOTE: do NOT implement getters OR setters for the statistic tracker class
NOTE: only a Tree should have a statistics tracker capable of tracking shade produced

why would you want to do this?
what is encapsulation, and how is this an example of it?
whats the difference between public, private and protected attributes?
*why is it arguable whether or not python implements true encapsulation?*

create a standalone function (i.e. not part of any class) that prints the
statistics of a given plant
