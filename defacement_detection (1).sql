-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Oct 08, 2024 at 10:58 AM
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
-- Database: `defacement_detection`
--

-- --------------------------------------------------------

--
-- Table structure for table `clients`
--

CREATE TABLE `clients` (
  `id` int(11) NOT NULL,
  `client_name` varchar(255) NOT NULL,
  `status` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `clients`
--

INSERT INTO `clients` (`id`, `client_name`, `status`) VALUES
(1, 'demo', 1),
(2, 'example', 1);

-- --------------------------------------------------------

--
-- Table structure for table `clients_urls`
--

CREATE TABLE `clients_urls` (
  `id` int(11) NOT NULL,
  `client_id` int(11) NOT NULL,
  `url` varchar(255) NOT NULL,
  `method_id` int(11) NOT NULL,
  `baseline` mediumtext NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `clients_urls`
--

INSERT INTO `clients_urls` (`id`, `client_id`, `url`, `method_id`, `baseline`) VALUES
(4, 1, 'http://127.0.0.1/Projects/planets%20project%2030-8-2023/planets.html', 3, '<!DOCTYPE html>\n<!-- saved from url=(0077)file:///E:/courses/C-Security/Programming/projects/Third%20project/menu.html# -->\n<html lang=\"en\"><head><meta http-equiv=\"Content-Type\" content=\"text/html; charset=UTF-8\">\n\n\n    <link rel=\"stylesheet\" href=\"./planets_files/menu.css\"> \n    \n    <title>random123</title>\n\n</head>\n    <body>\n        <section>\n            <ul>\n                <li data-text=\"Mercury\"><a href=\"https://solarsystem.nasa.gov/planets/mercury/overview/#:~:text=Mercury%20is%20the%20smallest%20planet%20in%20our%20solar%20system.,Venus%20is%20hotter.\">Mercury</a></li>\n                <li data-text=\"Venus\"><a href=\"https://solarsystem.nasa.gov/planets/venus/overview/#:~:text=Venus%20is%20the%20second%20planet%20from%20the%20Sun%20and%20Earth&#39;s,has%20clouds%20of%20sulfuric%20acid.\">Venus</a></li>\n                <li data-text=\"Earth\"><a href=\"https://solarsystem.nasa.gov/planets/earth/overview/#:~:text=Just%20slightly%20larger%20than%20nearby,from%20Old%20English%20and%20Germanic.\">Earth</a></li>\n                <li data-text=\"Mars\"><a href=\"https://solarsystem.nasa.gov/planets/mars/overview/#:~:text=%E2%80%8BMars%20is%20the%20fourth,more%20active%20in%20the%20past.\">Mars</a></li>\n                <li data-text=\"Jupiter\"><a href=\"https://solarsystem.nasa.gov/planets/jupiter/overview/#:~:text=Jupiter%20is%20covered%20in%20swirling,faint%20to%20see%20very%20well.\">Jupiter</a></li>\n                <li data-text=\"Saturn\"><a href=\"https://solarsystem.nasa.gov/planets/saturn/in-depth/#:~:text=Saturn%20is%20the%20sixth%20planet,also%20has%20dozens%20of%20moons.\">Saturn</a></li>\n                <li data-text=\"Uranus\"><a href=\"https://solarsystem.nasa.gov/planets/uranus/overview/#:~:text=Uranus%20is%20the%20seventh%20planet,a%20comet%20or%20a%20star.\">Uranus</a></li>\n                <li data-text=\"Neptune\"><a href=\"https://solarsystem.nasa.gov/planets/neptune/in-depth/#:~:text=Neptune%20is%20one%20of%20two,planets%2C%20Neptune%20is%20the%20densest.\">Neptune</a></li>\n            </ul>\n        </section>\n    </body>\n    </html>'),
(5, 2, 'www.example.com', 0, '');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `clients`
--
ALTER TABLE `clients`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `clients_urls`
--
ALTER TABLE `clients_urls`
  ADD PRIMARY KEY (`id`),
  ADD KEY `client_id` (`client_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `clients`
--
ALTER TABLE `clients`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `clients_urls`
--
ALTER TABLE `clients_urls`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `clients_urls`
--
ALTER TABLE `clients_urls`
  ADD CONSTRAINT `clients_urls_ibfk_1` FOREIGN KEY (`client_id`) REFERENCES `clients` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
