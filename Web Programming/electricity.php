<!DOCTYPE html>
<html>
<head>
    <title>Electricity Bill Calculator</title>
</head>
<body>
    <h2>Electricity Bill Calculator</h2>
    <form method="post">
        Enter Units Consumed: <input type="number" name="units" min="0" required><br>
        <input type="submit" name="submit" value="Calculate Bill">
    </form>
    <br>
    <?php
    if (isset($_POST['submit'])) 
    {
     $units =(int) $_POST['units'];
     $bill = 0;
     if ($units <= 100) 
     {
      $bill = $units * 1.50;
     }
     elseif ($units <= 200) 
     {
      $bill = (100 * 1.50) + (($units - 100) * 2.50);
     } 
     else
     {
      $bill = (100 * 1.50) + (100 * 2.50) + (($units - 200) * 4.00);
     }
     echo "Total Units Consumed: <strong>$units</strong><br>";
     echo "Total Electricity Bill: <strong>₹" . number_format($bill, 2) . "</strong>";
    }
    ?>
</body>
</html>
