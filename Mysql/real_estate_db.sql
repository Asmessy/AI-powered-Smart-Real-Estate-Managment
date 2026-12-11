-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3307
-- Generation Time: May 13, 2026 at 05:17 PM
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
-- Database: `real_estate_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `activity_log`
--

CREATE TABLE `activity_log` (
  `id` int(11) NOT NULL,
  `user_name` varchar(255) NOT NULL,
  `user_email` varchar(255) NOT NULL,
  `action` varchar(255) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `activity_log`
--

INSERT INTO `activity_log` (`id`, `user_name`, `user_email`, `action`, `created_at`) VALUES
(1, 'Admin', 'admin@gmail.com', 'Logged in', '2026-04-26 18:27:06'),
(2, 'don', 'don123@gmail.com', 'Signed up', '2026-04-26 18:34:27'),
(3, 'don', 'don123@gmail.com', 'Logged in', '2026-04-26 18:34:36'),
(4, 'Admin', 'admin@gmail.com', 'Logged in', '2026-04-27 14:04:02'),
(5, 'Admin', 'admin@gmail.com', 'Added property: Aura Villa', '2026-04-27 14:08:18'),
(6, 'don', 'don123@gmail.com', 'Logged in', '2026-04-27 14:09:40'),
(7, 'don', 'don123@gmail.com', 'Booked property: Aura Villa', '2026-04-27 14:09:49'),
(8, 'don', 'don123@gmail.com', 'Sent enquiry: Booking Issue', '2026-04-27 14:10:22'),
(9, 'Admin', 'admin@gmail.com', 'Logged in', '2026-04-28 15:20:07'),
(10, 'Admin', 'admin@gmail.com', 'Uploaded document: Aura_Villa_Property_Brochure.pdf', '2026-04-28 15:28:39'),
(11, 'don', 'don123@gmail.com', 'Logged in', '2026-04-28 17:40:47'),
(12, 'Admin', 'admin@gmail.com', 'Logged in', '2026-04-28 17:55:49'),
(13, 'don', 'don123@gmail.com', 'Logged in', '2026-04-28 18:06:16'),
(14, 'don', 'don123@gmail.com', 'Logged in', '2026-04-28 18:11:07'),
(15, 'don', 'don123@gmail.com', 'Logged in', '2026-04-28 18:16:48'),
(16, 'don', 'don123@gmail.com', 'Logged in', '2026-04-28 18:17:24'),
(17, 'don', 'don123@gmail.com', 'Logged in', '2026-04-28 18:21:35'),
(18, 'Admin', 'admin@gmail.com', 'Logged in', '2026-04-28 18:24:28'),
(19, 'don', 'don123@gmail.com', 'Logged in', '2026-04-29 14:20:13'),
(20, 'don', 'don123@gmail.com', 'Logged in', '2026-04-29 14:21:07'),
(21, 'don', 'don123@gmail.com', 'Logged in', '2026-04-29 14:38:07'),
(22, 'Admin', 'admin@gmail.com', 'Logged in', '2026-04-29 15:10:07'),
(23, 'Admin', 'admin@gmail.com', 'Added property: Dream resort', '2026-04-29 15:12:46'),
(24, 'Admin', 'admin@gmail.com', 'Added property: Parvati home', '2026-04-29 15:14:06'),
(25, 'Admin', 'admin@gmail.com', 'Uploaded document: Parvati_Home_Brochure.pdf', '2026-04-29 15:17:27'),
(26, 'Admin', 'admin@gmail.com', 'Uploaded document: Dream_Resort_Brochure.pdf', '2026-04-29 15:17:43'),
(27, 'don', 'don123@gmail.com', 'Logged in', '2026-04-29 15:18:01'),
(28, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-01 06:40:03'),
(29, 'Admin', 'admin@gmail.com', 'Added property: Shri Heights', '2026-05-01 07:17:16'),
(30, 'Admin', 'admin@gmail.com', 'Uploaded document: Shri_Heights_Brochure.pdf', '2026-05-01 07:19:37'),
(31, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-02 05:19:37'),
(32, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-07 17:50:46'),
(33, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-07 17:54:11'),
(34, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-07 17:56:01'),
(35, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-07 17:57:08'),
(36, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-13 06:40:49'),
(37, 'Test User', 'test@test.com', 'Signed up', '2026-05-13 07:09:58'),
(38, 'Test User', 'test@test.com', 'Logged in', '2026-05-13 07:10:24'),
(39, 'Test User', 'test@test.com', 'Submitted property listing: Green Valley Villa', '2026-05-13 07:11:24'),
(40, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-13 07:12:33'),
(41, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-13 07:14:43'),
(42, 'Raj', 'raj@gmailcom', 'Signed up', '2026-05-13 07:22:47'),
(43, 'Raj', 'raj@gmailcom', 'Logged in', '2026-05-13 07:22:56'),
(44, 'Raj', 'raj@gmailcom', 'Submitted property listing: New home', '2026-05-13 07:24:03'),
(45, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-13 07:24:20'),
(46, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-13 07:41:53'),
(47, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-13 07:42:09'),
(48, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-13 15:05:45'),
(49, 'Admin', 'admin@gmail.com', 'Approved user listing: Green Valley Villa by test@test.com', '2026-05-13 15:10:40'),
(50, 'Admin', 'admin@gmail.com', 'Approved user listing: New home by raj@gmailcom', '2026-05-13 15:11:09'),
(51, 'Admin', 'admin@gmail.com', 'Rejected user listing: New home by raj@gmailcom', '2026-05-13 15:11:17'),
(52, 'don', 'don123@gmail.com', 'Logged in', '2026-05-13 15:12:41'),
(53, 'don', 'don123@gmail.com', 'Submitted property listing: Sweet home', '2026-05-13 15:14:06'),
(54, 'Admin', 'admin@gmail.com', 'Logged in', '2026-05-13 15:14:20'),
(55, 'Admin', 'admin@gmail.com', 'Rejected user listing: Sweet home by don123@gmail.com', '2026-05-13 15:14:31'),
(56, 'don', 'don123@gmail.com', 'Booked property: Green Valley Villa', '2026-05-13 15:15:08');

-- --------------------------------------------------------

--
-- Table structure for table `bookings`
--

CREATE TABLE `bookings` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `property_id` int(11) NOT NULL,
  `status` varchar(50) DEFAULT 'pending',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `bookings`
--

INSERT INTO `bookings` (`id`, `user_id`, `property_id`, `status`, `created_at`) VALUES
(1, 2, 1, 'pending', '2026-04-27 14:09:49'),
(2, 2, 5, 'pending', '2026-05-13 15:15:08');

-- --------------------------------------------------------

--
-- Table structure for table `enquiries`
--

CREATE TABLE `enquiries` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `subject` varchar(255) DEFAULT NULL,
  `message` text NOT NULL,
  `status` varchar(50) DEFAULT 'new',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `enquiries`
--

INSERT INTO `enquiries` (`id`, `name`, `email`, `subject`, `message`, `status`, `created_at`) VALUES
(1, 'don', 'don123@gmail.com', 'Booking Issue', 'Not working', 'new', '2026-04-27 14:10:22');

-- --------------------------------------------------------

--
-- Table structure for table `leads`
--

CREATE TABLE `leads` (
  `id` int(11) NOT NULL,
  `customer_name` varchar(255) NOT NULL,
  `email` varchar(255) DEFAULT NULL,
  `phone` varchar(50) NOT NULL,
  `user_query` text DEFAULT NULL,
  `ai_response` text DEFAULT NULL,
  `preferred_location` varchar(255) DEFAULT NULL,
  `budget_range` varchar(100) DEFAULT NULL,
  `property_type` varchar(100) DEFAULT NULL,
  `lead_status` varchar(50) DEFAULT 'New',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `leads`
--

INSERT INTO `leads` (`id`, `customer_name`, `email`, `phone`, `user_query`, `ai_response`, `preferred_location`, `budget_range`, `property_type`, `lead_status`, `created_at`) VALUES
(1, 'Don', '', '9876543210', '\"I\'m interested in buying a villa, what are the prices?\"', 'Hello there!\n\nWe have the beautiful Aura Villa, which is a luxury villa available for Rs. 2,50,00,000. It\'s a 1-bed luxury villa with a private pool, located in Gandhinagar, Dharwad.\n\nIf you\'d like more details or wish to schedule a site visit, just let me know!', 'buying', '', '', 'New', '2026-04-28 17:42:40'),
(2, 'Don', '', '9876543210', '\"I\'m interested in buying a villa, what are the prices?\"', 'Hello there!\n\nWe have the beautiful Aura Villa, which is a luxury villa available for Rs. 2,50,00,000. It\'s a 1-bed luxury villa with a private pool, located in Gandhinagar, Dharwad.\n\nIf you\'d like more details or wish to schedule a site visit, just let me know!', 'buying', '', '', 'New', '2026-04-28 17:42:45'),
(3, 'Test User', 'test@example.com', '1234567890', 'Testing lead capture?', 'This is a test response.', 'Whitefield', '80L', 'Apartment', 'New', '2026-04-28 17:44:11'),
(4, 'Don', '', '9876543210', '\"I\'m interested in buying a villa, what are the prices?\"', 'Hello there!\n\nWe have the beautiful Aura Villa, a 1-bed luxury villa with a private pool, available for Rs. 2,50,00,000. It\'s located in Gandhinagar, Dharwad, and offers an exclusive lifestyle experience.\n\nLet me know if you\'d like more details or to schedule a site visit!', 'buying', '', '', 'New', '2026-04-28 17:50:02'),
(5, 'Don', 'don@gmail.com', '9876543210', '\"I\'m interested in buying a villa, what are the prices?\"', 'Hello there!\n\nWe have the beautiful Aura Villa, a 1-bed luxury villa with a private pool, available for Rs. 2,50,00,000. It\'s located in Gandhinagar, Dharwad, and offers an exclusive lifestyle experience.\n\nLet me know if you\'d like more details or to schedule a site visit!', 'buying', '', '', 'New', '2026-04-28 17:50:18'),
(6, 'Don', 'don@gmail.com', '9876543210', '\"I\'m interested in buying a villa, what are the prices?\"', 'Hello there!\n\nWe have the beautiful Aura Villa, a 1-bed luxury villa with a private pool, available for Rs. 2,50,00,000. It\'s located in Gandhinagar, Dharwad, and offers an exclusive lifestyle experience.\n\nLet me know if you\'d like more details or to schedule a site visit!', 'buying', '', '', 'New', '2026-04-28 17:50:22'),
(7, 'Don', 'don@gmail.com', '9876543210', '\"I\'m interested in buying a villa, what are the prices?\"', 'Hello there!\n\nWe have the beautiful Aura Villa, a premium luxury villa, available for Rs. 2,50,00,000. It\'s located in Gandhinagar, Dharwad, and comes with a private pool and many other premium features.\n\nIf you\'d like to know more or arrange a site visit, just let me know!', 'buying', '', '', 'New', '2026-04-28 17:51:35'),
(8, 'Don', 'don@gmail.com', '9876543210', '\"I\'m interested in buying a villa, what are the prices?\"', 'Hello there!\n\nWe have the beautiful Aura Villa, a premium luxury villa, available for Rs. 2,50,00,000. It\'s located in Gandhinagar, Dharwad, and comes with a private pool and many other premium features.\n\nIf you\'d like to know more or arrange a site visit, just let me know!', 'buying', '', '', 'New', '2026-04-28 17:51:38'),
(9, 'Don', 'don@gmail.com', '9876543210', 'I\'m interested in villa, can known the prices?', 'Hello there!\n\nWe have the beautiful Aura Villa, a 1-bed luxury villa with a private pool, available for Rs. 2,50,00,000. It\'s located in Gandhinagar, Dharwad, and offers an exclusive lifestyle experience.\n\nWould you like to know more about Aura Villa or perhaps schedule a site visit?', 'villa,', '', '', 'New', '2026-04-28 17:55:00'),
(10, 'donbhai', '', '9876464532', 'can I know the price of this Vela', 'Hello there!\n\nAssuming you\'re referring to **Aura Villa**, its price is **Rs. 2,50,00,000**. It\'s a premium 1-bed luxury villa located in Gandhinagar, Dharwad, featuring a private pool for an exclusive lifestyle.\n\nLet me know if you have any other questions!', '', '', '', 'New', '2026-04-28 18:23:42'),
(11, 'don', '', '9876464532', 'cool I am interested in it', 'Hello there! That\'s wonderful to hear you\'re interested!\n\nTo help me provide you with the right information, could you please let me know if you\'re interested in **Aura Villa** or **Prestige Green Gables**? Once I know which property you\'re referring to, I can share more details or connect you with one of our agents at Property Hub.', 'it', '', '', 'New', '2026-04-29 15:09:35'),
(12, 'Sam', 'sam123@gmail.com', '9393939393', 'ok cool I am interested', 'That\'s great to hear! To help me assist you better, could you please let me know which property you\'re interested in, or what specific features you\'re looking for?', '', '', '', 'New', '2026-05-01 06:39:52'),
(13, 'Shri', '', '9876464532', 'yeah that\'s look great okay I am interested for this property', 'Hello! We are thrilled to hear that you\'re interested! \n\nTo make sure I', '', '', '', 'Closed', '2026-05-01 07:22:52');

-- --------------------------------------------------------

--
-- Table structure for table `properties`
--

CREATE TABLE `properties` (
  `id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `location` varchar(255) NOT NULL,
  `price` varchar(100) NOT NULL,
  `land_size` varchar(100) NOT NULL,
  `bedrooms` int(11) NOT NULL DEFAULT 1,
  `feature` varchar(255) NOT NULL DEFAULT 'Garden',
  `image_url` varchar(255) NOT NULL DEFAULT 'images/villa1.jpg',
  `status` varchar(50) NOT NULL DEFAULT 'active',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `properties`
--

INSERT INTO `properties` (`id`, `title`, `location`, `price`, `land_size`, `bedrooms`, `feature`, `image_url`, `status`, `created_at`) VALUES
(1, 'Aura Villa', 'Gandhinagar, Dharwad', 'Rs.2,50,00,000', '40X60', 1, 'Pool', 'images/Home_07_House.jpg', 'active', '2026-04-27 14:08:18'),
(2, 'Dream resort', 'Dandeli', '2,50,0000', '60 X 80', 1, 'Pool', 'images/Home_12_Resort.jpg', 'active', '2026-04-29 15:12:46'),
(3, 'Parvati home', 'Mysore', '1,50,0000', '40 X60', 1, 'garden', 'images/Home_10_Flat.jpg', 'active', '2026-04-29 15:14:06'),
(4, 'Shri Heights', 'Hubli', '2,50,0000', '40 X60', 1, 'Open balcony', 'images/Home_07_House.jpg', 'active', '2026-05-01 07:17:16'),
(5, 'Green Valley Villa', 'Mumbai', '85,00,000', '1200 sq.ft', 2, 'Garden, Balcony', 'images/villa1.jpg', 'active', '2026-05-13 15:10:40'),
(6, 'New home', 'Hubli', '9000000', '30X40', 3, 'Pool', 'images/Home_10_Flat.jpg', 'active', '2026-05-13 15:11:09');

-- --------------------------------------------------------

--
-- Table structure for table `property_documents`
--

CREATE TABLE `property_documents` (
  `id` int(11) NOT NULL,
  `property_id` int(11) NOT NULL,
  `file_name` varchar(255) NOT NULL,
  `file_path` varchar(500) NOT NULL,
  `doc_type` varchar(100) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `property_documents`
--

INSERT INTO `property_documents` (`id`, `property_id`, `file_name`, `file_path`, `doc_type`, `created_at`) VALUES
(1, 1, 'Aura_Villa_Property_Brochure.pdf', 'data/uploaded_pdfs/Aura_Villa_Property_Brochure.pdf', 'brochure', '2026-04-28 15:28:39'),
(2, 3, 'Parvati_Home_Brochure.pdf', 'data/uploaded_pdfs/Parvati_Home_Brochure.pdf', 'price_sheet', '2026-04-29 15:17:27'),
(3, 2, 'Dream_Resort_Brochure.pdf', 'data/uploaded_pdfs/Dream_Resort_Brochure.pdf', 'brochure', '2026-04-29 15:17:43'),
(4, 4, 'Shri_Heights_Brochure.pdf', 'data/uploaded_pdfs/Shri_Heights_Brochure.pdf', 'brochure', '2026-05-01 07:19:37');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` varchar(50) NOT NULL DEFAULT 'customer',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `email`, `password`, `role`, `created_at`) VALUES
(1, 'Admin', 'admin@gmail.com', 'scrypt:32768:8:1$40F3mILGwbRt3qdW$112d2a0010d0825c1db3313e30c7fab4a0a2a5a0abea450e0f003c056d1b0df628a8056881a05e63b305c58de3725da099ed19506d6226b95d18bc039860f6a0', 'admin', '2026-04-26 18:24:56'),
(2, 'don', 'don123@gmail.com', 'scrypt:32768:8:1$40QPqMi7AUw5uom9$3dabb264e94018a1a6eb33b8b34b6e7f91650fc41de9a8034232bc098a67baa3703b00e556c9dbfca94ecc72fad2c1b2ecac71763a889b968c5cb515acc475fd', 'customer', '2026-04-26 18:34:27'),
(3, 'Test User', 'test@test.com', 'scrypt:32768:8:1$XgL5lhApnQ95BVRd$0def422fe3a0507134dca92096942d5b5a51b2d64385100be13b9de8a57b415707f7be7bf3f968c3fd27543f7536013280d9b1938ea0c003d6a22de4107d3006', 'customer', '2026-05-13 07:09:58'),
(4, 'Raj', 'raj@gmailcom', 'scrypt:32768:8:1$4YJ3ki5gIvEPSnJA$79b532aff6106ee54ffb35bdcc913e6ef7c73fd6615037922e5bf036eff74b76e76ffbeed6dffc513dd5e3d649af95db9e3ef523841d8b0dd14a3e8f007cc770', 'customer', '2026-05-13 07:22:47');

-- --------------------------------------------------------

--
-- Table structure for table `user_listings`
--

CREATE TABLE `user_listings` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `user_name` varchar(255) NOT NULL,
  `user_email` varchar(255) NOT NULL,
  `title` varchar(255) NOT NULL,
  `location` varchar(255) NOT NULL,
  `price` varchar(100) NOT NULL,
  `land_size` varchar(100) NOT NULL,
  `bedrooms` int(11) NOT NULL DEFAULT 1,
  `has_pool` tinyint(1) NOT NULL DEFAULT 0,
  `has_garden` tinyint(1) NOT NULL DEFAULT 0,
  `has_balcony` tinyint(1) NOT NULL DEFAULT 0,
  `image_url` varchar(255) NOT NULL DEFAULT 'images/villa1.jpg',
  `status` varchar(50) NOT NULL DEFAULT 'pending',
  `admin_note` text DEFAULT NULL,
  `property_id` int(11) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `user_listings`
--

INSERT INTO `user_listings` (`id`, `user_id`, `user_name`, `user_email`, `title`, `location`, `price`, `land_size`, `bedrooms`, `has_pool`, `has_garden`, `has_balcony`, `image_url`, `status`, `admin_note`, `property_id`, `created_at`, `updated_at`) VALUES
(1, 3, 'Test User', 'test@test.com', 'Green Valley Villa', 'Mumbai', '85,00,000', '1200 sq.ft', 2, 0, 1, 1, 'images/villa1.jpg', 'approved', '', 5, '2026-05-13 07:11:24', '2026-05-13 07:11:24'),
(2, 4, 'Raj', 'raj@gmailcom', 'New home', 'Hubli', '9000000', '30X40', 3, 1, 0, 0, 'images/Home_10_Flat.jpg', 'rejected', 'Your property is denied.', 6, '2026-05-13 07:24:03', '2026-05-13 07:24:03'),
(3, 2, 'don', 'don123@gmail.com', 'Sweet home', 'Hubli', '2,50,0000', '40 X60', 1, 1, 0, 0, 'images/Home_07_House.jpg', 'rejected', 'Your property is denied.', NULL, '2026-05-13 15:14:06', '2026-05-13 15:14:06');

-- --------------------------------------------------------

--
-- Table structure for table `wishlist`
--

CREATE TABLE `wishlist` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `property_id` int(11) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `wishlist`
--

INSERT INTO `wishlist` (`id`, `user_id`, `property_id`, `created_at`) VALUES
(1, 2, 1, '2026-04-27 14:10:47');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `activity_log`
--
ALTER TABLE `activity_log`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `bookings`
--
ALTER TABLE `bookings`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `enquiries`
--
ALTER TABLE `enquiries`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `leads`
--
ALTER TABLE `leads`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `properties`
--
ALTER TABLE `properties`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `property_documents`
--
ALTER TABLE `property_documents`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indexes for table `user_listings`
--
ALTER TABLE `user_listings`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `wishlist`
--
ALTER TABLE `wishlist`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`,`property_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `activity_log`
--
ALTER TABLE `activity_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=57;

--
-- AUTO_INCREMENT for table `bookings`
--
ALTER TABLE `bookings`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `enquiries`
--
ALTER TABLE `enquiries`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `leads`
--
ALTER TABLE `leads`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- AUTO_INCREMENT for table `properties`
--
ALTER TABLE `properties`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `property_documents`
--
ALTER TABLE `property_documents`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `user_listings`
--
ALTER TABLE `user_listings`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `wishlist`
--
ALTER TABLE `wishlist`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
