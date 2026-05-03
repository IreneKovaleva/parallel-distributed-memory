package task1;

import java.util.Random;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;

public class RaceConditionFixed implements Scenario {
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

                    long amount = random.nextInt(100);
                    
                    // Use a single lock for the whole bank to avoid deadlocks
                    // and strictly fix the race condition.
                    synchronized (bank) {
                        if (from.getBalance() >= amount) {
                            from.withdraw(amount);
                            to.deposit(amount);
                        }
                    }
                }
            });
        }

        executor.shutdown();
        executor.awaitTermination(1, TimeUnit.MINUTES);
    }
}
