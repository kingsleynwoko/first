import java.util.*;
import java.util.Random;
import java.text.NumberFormat;
import java.util.concurrent.ThreadLocalRandom;
import java.io.FileWriter;
import java.io.IOException;
import java.io.*;
import java.util.Scanner;
import java.lang.Math;
class Main {
    public static void main(String[] args) {
        double balance = 1000.00, pot = 0.00;
        int cardcount, splitcardcount, dealercardcount, hand, split, hist1, hist2, hist3, dealerhand, dealerhist1, dealerhist2, dealterhist3;
        char entrance = 'd', card1 = 'd', card2 = 'd', card3 = 'd', card4 = 'd', card5 = 'd', splitcard1 = 'd', splitcard2 = 'd', splitcard3 = 'd', splitcard4 = 'd', splitcard5 = 'd', dealercard1 = 'd', dealercard2 = 'd', dealercard3 = 'd', dealercard4 = 'd', dealercard5 = 'd';
        Random yourcards = new Random();
        Random dealercards = new Random();
        try {
            File usergames = new File("usergames");
            Scanner filereader = new Scanner(usergames);
                while (filereader.hasNextLine()) {
                    String data = filereader.nextLine();
                    String[] gamefile = data.split(",");
                    System.out.println(gamefile[0]);
                    balance = Double.parseDouble(gamefile[0]);
                    System.out.println(gamefile[1]);
                    hand = Integer.parseInt(gamefile[1]);
                    System.out.println(gamefile[2]);
                    split = Integer.parseInt(gamefile[2]);
                    
            }
        }
    }
}