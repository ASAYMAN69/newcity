
import { CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { BookMarked, Users } from 'lucide-react';
import { IndexTemplate } from '@/components/layout/index-template';
import { EntityCardLink, ListingCard, IconChip } from '@/components/cards/shared';

export default function StudentSupportPage() {
  const supportServices = [
    {
      title: 'Book Stores',
      description: 'Find academic and general books.',
      icon: BookMarked,
      href: '/student-support/book-stores',
    },
    {
      title: 'Local Tutors',
      description: 'Get help from expert tutors nearby.',
      icon: Users,
      href: '/student-support/tutors',
    },
  ];

  return (
    <IndexTemplate
      container="default"
      title={
        <>
          Student <span className="text-primary">Support Hub</span>
        </>
      }
      description="Essential resources for your academic journey. Find book stores and expert local tutors to help you succeed."
    >
      <div className="grid grid-cols-1 gap-8 md:grid-cols-2">
        {supportServices.map((service) => (
          <EntityCardLink key={service.title} href={service.href}>
            <ListingCard className="cursor-pointer text-center">
              <CardHeader className="items-center p-8">
                <IconChip icon={service.icon} />
                <CardTitle>{service.title}</CardTitle>
                <CardDescription className="text-base">{service.description}</CardDescription>
              </CardHeader>
            </ListingCard>
          </EntityCardLink>
        ))}
      </div>
    </IndexTemplate>
  );
}
