-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jul 24, 2025 at 05:22 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `finance_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `loandetails`
--

CREATE TABLE `loandetails` (
  `occupation` varchar(200) NOT NULL,
  `numberofyears` float NOT NULL,
  `principalamount` float NOT NULL,
  `loanoptions` varchar(200) NOT NULL,
  `interestrate` float NOT NULL,
  `amount` float NOT NULL,
  `name` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `loandetails`
--

INSERT INTO `loandetails` (`occupation`, `numberofyears`, `principalamount`, `loanoptions`, `interestrate`, `amount`, `name`) VALUES
('Lawyer', 15, 100000, 'Personal Loan', 18, 370000, 'Manjot'),
('Buisness', 2, 5000000, 'Business Loan', 12, 6200000, 'Pawanjot');

-- --------------------------------------------------------

--
-- Table structure for table `occupationtable`
--

CREATE TABLE `occupationtable` (
  `occupation` varchar(200) NOT NULL,
  `category` varchar(200) NOT NULL,
  `annualincome` float NOT NULL,
  `investmentoptions` varchar(200) NOT NULL,
  `profitpercentage` float NOT NULL,
  `finalincome` float NOT NULL,
  `Name` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `occupationtable`
--

INSERT INTO `occupationtable` (`occupation`, `category`, `annualincome`, `investmentoptions`, `profitpercentage`, `finalincome`, `Name`) VALUES
('sports', 'ESM', 3000000, 'DEBENTURES', 9, 3270000, 'banda'),
('buisnessman', 'General', 100000, 'PROPERTY', 15, 115000, 'manjot'),
('Doctor', 'SC', 1000000, 'Bank', 2.5, 1025000, 'nardeep'),
('Lawyer', 'General', 500000, 'SHARE MARKET', 12, 560000, 'pawan'),
('Trader', 'OBC', 500000, 'FD', 7.5, 537500, 'riya'),
('Lawyer', 'General', 150000, 'SHARE MARKET', 12, 168000, 'Rohan');

-- --------------------------------------------------------

--
-- Table structure for table `register`
--

CREATE TABLE `register` (
  `aadharno` varchar(200) NOT NULL,
  `name` varchar(10) NOT NULL,
  `phoneno` bigint(10) NOT NULL,
  `gender` varchar(200) NOT NULL,
  `dob` date NOT NULL,
  `address` varchar(200) NOT NULL,
  `occupation` varchar(200) NOT NULL,
  `category` varchar(200) NOT NULL,
  `pic` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `register`
--

INSERT INTO `register` (`aadharno`, `name`, `phoneno`, `gender`, `dob`, `address`, `occupation`, `category`, `pic`) VALUES
('123123123123', 'rohit', 5431223451, 'Male', '1995-02-08', 'mumbai', 'Builder', 'ST', '1753064760ai-generative-a-man-on-solid-color-backgroundshoot-with-surprise-facial-expression-photo.jpg'),
('123412341234', 'deepti', 9876543210, 'Female', '2010-03-23', 'delhi', 'Doctor', 'OBC', '1753054759images.jpeg'),
('123456789012', 'manjot', 8567901234, 'Male', '2005-02-16', 'jalandhar', 'buisnessman', 'General', '1753063540pexels-simon-robben-55958-614810.jpg'),
('432143214321', 'sneha', 9417445678, 'Female', '2006-07-12', 'London', 'buisnessman', 'General', '1753064182depositphotos_43565715-stock-photo-smiling-woman-face.jpg'),
('941795041812', 'lovish', 9417950418, 'Male', '2006-10-19', 'jalandhar city', 'Lawyer', 'SC', '1753054087ai-generative-a-man-on-solid-color-backgroundshoot-with-surprise-facial-expression-photo.jpg'),
('987698769876', 'bhavya', 5678956789, 'Female', '2000-07-27', 'Newyork', 'Lawyer', 'General', '1753064527istockphoto-1473207467-612x612.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `user`
--

CREATE TABLE `user` (
  `username` varchar(200) NOT NULL,
  `usertype` varchar(200) NOT NULL,
  `password` int(10) NOT NULL,
  `pic` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `user`
--

INSERT INTO `user` (`username`, `usertype`, `password`, `pic`) VALUES
('harcharan', 'Admin', 2061, '1753294776captured_photo.jpg'),
('Manjot', 'Admin', 1602, '1753254041pexels-simon-robben-55958-614810.jpg'),
('nardeep', 'Employee', 1234, '1753254126photo-1507003211169-0a1dd7228f2d.jpeg');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `loandetails`
--
ALTER TABLE `loandetails`
  ADD PRIMARY KEY (`name`);

--
-- Indexes for table `occupationtable`
--
ALTER TABLE `occupationtable`
  ADD PRIMARY KEY (`Name`);

--
-- Indexes for table `register`
--
ALTER TABLE `register`
  ADD PRIMARY KEY (`aadharno`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `user`
--
ALTER TABLE `user`
  ADD PRIMARY KEY (`username`),
  ADD UNIQUE KEY `password` (`password`),
  ADD UNIQUE KEY `password_2` (`password`),
  ADD UNIQUE KEY `password_3` (`password`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
