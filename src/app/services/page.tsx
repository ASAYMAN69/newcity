'use client';
import { Services } from '@/components/services';
import { useRouter } from 'next/navigation';

export default function ServicesPage() {
  const router = useRouter();

  const handleRentClick = () => {
    router.push('/rentals');
  };

  return (
    <main className="container max-w-7xl mx-auto py-12 px-4">
      <Services onRentClick={handleRentClick} />
    </main>
  );
}
