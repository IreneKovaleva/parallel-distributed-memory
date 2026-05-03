package task1;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public class Bank {
    public static class Account {
        private final int id;
        private long balance;

        public Account(int id, long balance) {
            this.id = id;
            this.balance = balance;
        }

        public long getBalance() {
            return balance;
        }

        public int getId() {
            return id;
        }

        public synchronized void deposit(long amount) {
            balance += amount;
        }

        public synchronized void withdraw(long amount) {
            balance -= amount;
        }

        public void depositUnsafe(long amount) {
            balance += amount;
        }

        public void withdrawUnsafe(long amount) {
            balance -= amount;
        }
        
        public long getBalanceUnsafe() {
            return balance;
        }
    }

    private final List<Account> accounts;

    public Bank(int count) {
        accounts = new ArrayList<>();
        Random random = new Random();
        for (int i = 0; i < count; i++) {
            accounts.add(new Account(i, 1000 + random.nextInt(9001)));
        }
    }

    public List<Account> getAccounts() {
        return accounts;
    }

    public Account getAccount(int id) {
        return accounts.get(id);
    }

    public int size() {
        return accounts.size();
    }

    public long totalBalance() {
        return accounts.stream().mapToLong(Account::getBalance).sum();
    }
}
