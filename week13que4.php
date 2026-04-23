<?php

echo "<h3>ARRAY FUNCTIONS DEMO</h3>";

$arr = [25, 10, 45, 5, 30];

echo "Original Array:<br>";
print_r($arr);
echo "<br><br>";

sort($arr);
echo "Sorted Array:<br>";
print_r($arr);
echo "<br>";

echo "Max Value: " . max($arr) . "<br>";
echo "Min Value: " . min($arr) . "<br>";
echo "Sum: " . array_sum($arr) . "<br>";


echo "<h3>MATH FUNCTIONS DEMO</h3>";

echo "Square root of 16: " . sqrt(16) . "<br>";
echo "2^3 = " . pow(2, 3) . "<br>";
echo "Absolute of -10: " . abs(-10) . "<br>";
echo "Ceil of 3.7: " . ceil(3.7) . "<br>";
echo "Floor of 3.7: " . floor(3.7) . "<br>";


echo "<h3>DATE FUNCTIONS DEMO</h3>";

echo "Current Date: " . date("Y-m-d") . "<br>";
echo "Current Time: " . date("H:i:s") . "<br>";


echo "<h3>REGEX FUNCTIONS DEMO</h3>";

$text = "My email is test123@gmail.com";

if (preg_match("/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}/", $text, $match)) {
    echo "Email found: " . $match[0] . "<br>";
}

echo "Replaced text: " . preg_replace("/gmail/", "yahoo", $text) . "<br>";

$words = preg_split("/\s+/", "PHP is powerful language");
echo "Words:<br>";
print_r($words);

?>


