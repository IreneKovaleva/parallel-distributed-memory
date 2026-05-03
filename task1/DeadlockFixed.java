package task1;

import java.util.Random;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;

public class DeadlockFixed implements Scenario {
    @Override
    public void run(Bank bank, int threads, int transfers) throws Exception {
        ExecutorService executor = Executors.newFixedThreadPool(threads);
        Random random = new Random();

        for (int i = 0; i < threads; i++) {
            executor.execute(() -> {
                for (int j = 0; j < transfers; j++) {
                    Bank.Account from = bank.getAccount(random.nextInt(bank.size()));
                    Bank.Account to = bank.getAccount(random.nextInt(bank.size()));
                    if (from == to) continue;

                    Bank.Account first = from.getId() < to.getId() ? from : to;
                    Bank.Account second = from.getId() < to.getId() ? to : from;

                    synchronized (first) {
                        synchronized (second) {
                            long amount = random.nextInt(100);
                            if (from.getBalance() >= amount) {
                                from.withdraw(amount);
                                to.deposit(amount);
                            }
                        }
                    }
                }
            });
        }

        executor.shutdown();
        executor.awaitTermination(1, TimeUnit.MINUTES);
    }
}
