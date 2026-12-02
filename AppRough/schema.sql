-- Tables and sample data (from the finished Milestone 2 file).
-- Trigger and stored procedures live in routines.sql.
DROP TABLE IF EXISTS ALG_USAGE;
DROP TABLE IF EXISTS SOLVE;
DROP TABLE IF EXISTS ALGORITHM;
DROP TABLE IF EXISTS CUBE_TYPE;
DROP TABLE IF EXISTS FRIEND_REQUEST;
DROP TABLE IF EXISTS `USER`;

CREATE TABLE `USER` (
 USER_ID INT NOT NULL UNIQUE AUTO_INCREMENT PRIMARY KEY,
 USERNAME VARCHAR(20) NOT NULL UNIQUE,
 EMAIL VARCHAR(30) NOT NULL UNIQUE,
 DISPLAY_NAME VARCHAR(20)
);

CREATE TABLE FRIEND_REQUEST (
 REQUESTER_ID INT,
 RECIPIENT_ID INT,
 STATUS VARCHAR(10),
 PRIMARY KEY (REQUESTER_ID, RECIPIENT_ID),
 FOREIGN KEY (REQUESTER_ID) REFERENCES `USER`(USER_ID),
 FOREIGN KEY (RECIPIENT_ID) REFERENCES `USER`(USER_ID)
);

CREATE TABLE CUBE_TYPE (
 CUBE_ID INT NOT NULL UNIQUE AUTO_INCREMENT PRIMARY KEY,
 NAME VARCHAR(10)
);

CREATE TABLE ALGORITHM (
 ALG_ID INT NOT NULL UNIQUE AUTO_INCREMENT PRIMARY KEY,
 USER_ID INT,
 NAME VARCHAR(20),
 NOTATION VARCHAR(100) NOT NULL,
 DESCRIPTION VARCHAR(150),
 CUBE_ID INT,
 FOREIGN KEY (USER_ID) REFERENCES `USER`(USER_ID),
 FOREIGN KEY (CUBE_ID) REFERENCES CUBE_TYPE(CUBE_ID)
);

CREATE TABLE SOLVE (
 SOLVE_ID INT NOT NULL UNIQUE AUTO_INCREMENT PRIMARY KEY,
 USER_ID INT,
 CUBE_ID INT,
 TIME BIGINT NOT NULL,
 SCRAMBLE VARCHAR(100),
 DATE TIMESTAMP NOT NULL,
 PENALTY VARCHAR(3),
 FOREIGN KEY (USER_ID) REFERENCES `USER`(USER_ID),
 FOREIGN KEY (CUBE_ID) REFERENCES CUBE_TYPE(CUBE_ID)
);

CREATE TABLE ALG_USAGE (
 ALG_ID INT,
 SOLVE_ID INT,
 NOTES VARCHAR(150),
 PRIMARY KEY (ALG_ID, SOLVE_ID),
 FOREIGN KEY (ALG_ID) REFERENCES ALGORITHM(ALG_ID),
 FOREIGN KEY (SOLVE_ID) REFERENCES SOLVE(SOLVE_ID)
);

INSERT INTO `USER` (USERNAME, EMAIL, DISPLAY_NAME) VALUES
('cubemaster88', 'cubemaster88@email.com', 'Cube Master'),
('speedy_sam', 'sam.turner@email.com', NULL),
('rubiksrita', 'rita.gomez@email.com', 'Rita G'),
('zzperm_zack', 'zack.w@email.com', 'Zack'),
('lucy_lube', 'lucy.chen@email.com', NULL),
('oll_andy', 'andy.patel@email.com', NULL),
('pll_priya', 'priya.s@email.com', 'Priya'),
('blindfold_ben', 'ben.k@email.com', 'Ben K'),
('f2l_fiona', 'fiona.m@email.com', 'Fiona'),
('sub10_jake', 'jake.r@email.com', 'Jake'),
('repeater123', 'ree-peetr@email.com', 'Peter');

INSERT INTO CUBE_TYPE (NAME) VALUES
('2x2'),
('3x3'),
('4x4'),
('5x5'),
('6x6'),
('7x7'),
('Pyraminx'),
('Megaminx'),
('Skewb'),
('Square-1');

INSERT INTO FRIEND_REQUEST (REQUESTER_ID, RECIPIENT_ID, STATUS) VALUES
(1, 2, 'ACCEPTED'),
(1, 3, 'ACCEPTED'),
(2, 4, 'PENDING'),
(3, 5, 'ACCEPTED'),
(4, 6, 'DECLINED'),
(5, 7, 'PENDING'),
(6, 8, 'ACCEPTED'),
(7, 9, 'ACCEPTED'),
(3, 9, 'ACCEPTED'),
(8, 10, 'PENDING'),
(9, 1, 'DECLINED');

INSERT INTO ALGORITHM (USER_ID, NAME, NOTATION, DESCRIPTION, CUBE_ID) VALUES
(1, 'Sune', 'R U R'' U R U2 R''', 'Common OLL case that looks like a fish', 2),
(1, 'Antisune', 'R U R'' U R U2 R''', 'Like sune, but is oriented differently (look at the front yellow corner)', 2),
(2, 'Sexy Move', 'R U R'' U''', '4-move trigger for inserting corners and in many other situations', 2),
(3, 'T-Perm', 'R U R'' U'' R'' F R2 U'' R'' U'' R U R'' F''', NULL, 2),
(5, 'Sledgehammer', 'R'' F R F''', NULL, 2),
(6, 'Jb-Perm', 'R U R'' F'' R U R'' U'' R'' F R2 U'' R'' U''', NULL, 1),
(7, 'Ua-Perm', 'R U'' R U R U R U'' R'' U'' R2', 'PLL that cycles three edges counterclockwise', 2),
(8, 'Anti-Sune', 'R U2 R'' U'' R U'' R''', 'Mirror of Sune that orients three corners', 2),
(9, 'H-Perm', 'M2 U M2 U2 M2 U M2', 'PLL that swaps two pairs of opposite edges', 2),
(10, 'Z-Perm', 'M'' U M2 U M2 U M'' U2 M2', 'PLL that swaps two pairs of adjacent edges', 2);

INSERT INTO SOLVE (USER_ID, CUBE_ID, TIME, SCRAMBLE, DATE, PENALTY) VALUES
(1, 3, 14532, 'R U2 F'' D L2 B R'' U'' F2 D2 L B2 U R2 F L'' D'' B U2', '2026-09-01 18:30:00', NULL),
(1, 2, 8909, 'L D2 F'' U B2 U R'' L'' R2 L2 B D U R2 D''', '2026-09-02 23:10:00', NULL),
(6, 2, 6909, 'L D2 F'' U B2 U R'' L'' R2 L2 B D U R2 D''', '2026-09-02 23:10:00', NULL),
(2, 2, 18210, 'D2 L'' B2 U F R2 D'' L2 U2 B'' R F2 D L U'' R2 B F'' U', '2026-09-03 12:15:42', '+2'),
(3, 1, 3874, NULL, '2026-09-05 20:05:10', NULL),
(4, 6, 22907, 'F2 U'' R2 D B2 L U2 F'' R'' D2 B L2 U F D'' R U'' B2 L''', '2026-09-08 09:45:31', NULL),
(5, 5, 16445, 'B'' U2 L F2 D'' R2 U B L'' D2 F'' R U2 B2 D L2 F U'' R''', '2026-09-10 16:20:05', NULL),
(6, 5, 6320, NULL, '2026-09-12 19:10:55', NULL),
(7, 4, 12981, 'U R2 F'' D2 L B'' U2 R F D'' L2 U'' B R'' D2 F2 L'' U B2', '2026-09-15 14:00:23', NULL),
(8, 3, 31650, 'L2 D'' F U2 R'' B2 D L'' F2 U R2 B'' D2 L U'' F R B2 D''', '2026-09-18 21:35:48', 'DNF'),
(9, 1, 2915, 'U'' R2 F U R'' F2 U'' R U2 F''', '2026-09-20 11:25:17', NULL),
(10, 7, 9763, 'F'' R2 U D'' B2 L U'' F2 R'' D L2 U2 B F'' D2 R U'' L'' B', '2026-09-22 17:50:09', NULL);

INSERT INTO ALG_USAGE (ALG_ID, SOLVE_ID, NOTES) VALUES
(1, 1, 'Felt a little slower than usual.'),
(3, 1, 'Worked very well.'),
(4, 2, 'My finger slipped and I completely messed it up.'),
(6, 3, NULL),
(8, 4, NULL),
(5, 5, NULL),
(7, 7, 'This algorithm is one of my favorites. I got a Ua perm and I think I performed it pretty well.'),
(9, 8, NULL),
(6, 9, NULL),
(10, 10, NULL);
