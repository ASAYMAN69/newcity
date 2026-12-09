import { CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { SectionHeader } from './layout/section';
import { EntityCardLink, ListingCard, IconChip } from './cards/shared';
import { Home, UtensilsCrossed, Sofa, Users, BookOpenCheck } from 'lucide-react';
import { cn } from '@/lib/utils';
import Link from 'next/link';

type Service = {
  title: string;
  description: string;
  icon: React.ElementType;
  enabled: boolean;
  href?: string;
  onClick?: () => void;
};

type ServicesProps = {
  onRentClick: () => void;
};

export function Services({ onRentClick }: ServicesProps) {
  const services: Service[] = [
    {
      title: 'Rent a house',
      description: 'Find your perfect home',
      icon: Home,
      enabled: true,
      onClick: onRentClick,
    },
    {
      title: 'Catering',
      description: 'Delicious meals at your doorstep',
      icon: UtensilsCrossed,
      enabled: true,
      href: '/catering',
    },
    {
      title: 'Furnitures',
      description: 'Furnish your new home with ease',
      icon: Sofa,
      enabled: true,
      href: '/furniture'
    },
    {
      title: 'Local Assistance',
      description: 'Get help from local experts',
      icon: Users,
      enabled: true,
      href: '/assistant',
    },
     {
      title: 'Student Support',
      description: 'Find tutors and book stores',
      icon: BookOpenCheck,
      enabled: true,
      href: '/student-support',
    },
  ];

  const ServiceCard = ({ service }: { service: Service }) => {
    const isClickable = service.enabled && (service.href || service.onClick);

    const cardContent = (
      <ListingCard
        onClick={service.onClick}
        className={cn(
          'text-center',
          isClickable
            ? 'cursor-pointer'
            : 'cursor-not-allowed bg-muted/50 opacity-50'
        )}
      >
        <CardHeader className="items-center">
          <IconChip icon={service.icon} />
          <CardTitle>{service.title}</CardTitle>
          <CardDescription>{service.description}</CardDescription>
        </CardHeader>
      </ListingCard>
    );

    if (service.enabled && service.href) {
      return <EntityCardLink href={service.href}>{cardContent}</EntityCardLink>;
    }

    return cardContent;
  };


  return (
    <section className="mx-auto w-full max-w-5xl">
      <SectionHeader
        title="Our Services"
        description="Everything you need for a smooth transition."
      />
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        {services.map((service) => (
          <ServiceCard key={service.title} service={service} />
        ))}
      </div>
    </section>
  );
}

    