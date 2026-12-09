'use client';
import { Services } from '@/components/services';
import { useRouter } from 'next/navigation';

export default function ServicesPage() {
  const router = useRouter();

  const handleRentClick = () => {
    router.push('/rentals');
  };

  return (
    <div className="container mx-auto max-w-7xl px-4 py-10 sm:py-12">
      <Services onRentClick={handleRentClick} />
    </div>
  );
}
