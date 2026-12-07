<?php

$students = array("Anu", "Rahul", "Meera", "Arun", "Divya");

echo "<h3>Original Student Names:</h3>";
print_r($students);

// Ascending order
sort($students);

echo "<br><br><h3>After sort() - Ascending Order:</h3>";
print_r($students);

// Ascending order preserving keys
asort($students);

echo "<br><br><h3>After asort() - Ascending Order:</h3>";
print_r($students);

// Descending order preserving keys
arsort($students);

echo "<br><br><h3>After arsort() - Descending Order:</h3>";
print_r($students);

// Clear the array
$students = array();

echo "<br><br><h3>After Clearing the Array:</h3>";
print_r($students);

?>

