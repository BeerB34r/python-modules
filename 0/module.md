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
type hinting is optional, but encouraged, unless otherwise specified in this
module.

## AI instructions

AI is not a teaching tool, do not use it for any part of this module. you are
only robbing yourself of the opportunity to learn by taking such a shortcut.


## ex0

create a function `ft_hello_garden()` that puts the string
"Hello, Garden Community!" to the standard output

## ex1

create a funcion `ft_garden_name()` that prompts the user for a name, and then
puts that name, and the string "Status: Growing well!" to the standard output

this function can fail, how?
*is there a way for you to make sure this never happens?*

## ex2

create a function `ft_plot_area()` that prompts the user for a length, then a
width, then multiplies these together and puts that to the standard output with
a small label

this function can fail in a different way than ex1, how and why?
*is there a way for you to make sure this never happens?*

## ex3

create a function `ft_harvest_total()` that prompts the user to answer the same
question 4 times; how much did you harvest on day \[1, 2,..., 4\]? sum up the
answers, and print out the total harvest!
NOTE: you are not allowed to write the `input()` function more than once!

## ex4

create a function `ft_plant_age()` that prompts the user to tell you how old
their plant is in days, and if its older than 60 days outputs one message,
otherwise it prints a different one.

## ex5

create a function `ft_water_reminder()` that prompts the user to tell you how
many days ago they watered their plants. if its longer than two days, remind
them to water their plants. otherwise, tell them their plants are doing fine

## ex6

make two functions, `ft_count_harvest_iterative()` and
`ft_count_harvest_recursive()`. they should both prompt the user for how many
days it is until harvest, and then count up to that day. on the final day, you
should let the user know that it is harvest time
one of these functions must be written iteratively, the other recursively
NOTE: you are not allowed to write the `input()` function more than once per function!

what is recursion?
what is iteration?
why would you use one over the other?
is one more useful than the other?

## ex7

write a function, `ft_seed_inventory()` that takes three arguments:
- the seed type, as a string
- the quantity, as an int
- the unit, as a string

it should print however much of the seed it gets, using a different format for
each type of unit you support.
you are required to support (at minimum):
- "packets", seeds that are measured in available packets
- "grams", seeds that are measured in total grams
- "area", seeds that are measured in square meters

if you do not support the amount given as parameter, you must print out an
informative message to the standard error

NOTE: type hinting is required for this exercise


## Reflection

sit back and think about the code you've written. what have you learned, and
where can you use the principles youve put into practice? the exercises are
contrived on purpose, but their principles are quite useful and serve as the
building blocks for the rest of the modules.

throughout this module, i've hinted at there being a way to prevent the errors
that may occur during execution. we will go into further details on how to do
proper error handling in python in a later module. however, if you feel up to
it, you can go back and make sure that it at least doesn't crash ;)
if you do, you get a gold star!
