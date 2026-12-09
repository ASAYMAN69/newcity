'use client';
import { Services } from '@/components/services';
import { useRouter } from 'next/navigation';
import { PageContainer } from '@/components/layout/page-container';

export default function ServicesPage() {
  const router = useRouter();

  const handleRentClick = () => {
    router.push('/rentals');
  };

  return (
    <PageContainer variant="wide" spacing="page">
      <Services onRentClick={handleRentClick} />
    </PageContainer>
  );
}
