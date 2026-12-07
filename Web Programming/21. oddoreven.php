<form method="GET">
    Num <input type="text" name="n">
    <input type="submit" value="Check">
</form>

<?php
if(isset($_GET['n']))
{
    $n = $_GET['n'];

    if($n % 2 == 0)
    {
        echo "$n is even";
    }
    else
    {
        echo "$n is odd";
    }
}
?>

