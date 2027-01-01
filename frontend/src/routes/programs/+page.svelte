<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet } from '#lib/api';

	type Program = {
		slug: string;
		name: string;
		description: string;
		target_grade: string;
		duration_days: number;
		skill: { name: string; icon: string | null };
	};

	let programs = $state<Program[]>([]);
	let error = $state('');

	onMount(async () => {
		try {
			programs = await apiGet<Program[]>('/programs');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load programs.';
		}
	});
</script>

<section class="page">
	<p class="eyebrow">Programs</p>
	<h1 class="mt-4 text-5xl md:text-6xl">Classroom programs</h1>
	<p class="lede">Published CAMDEEP programs for classroom implementation.</p>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	<div class="mt-10 grid gap-5 md:grid-cols-2">
		{#each programs as program}
			<a href={`/programs/${program.slug}`} class="card card-hover p-6">
				<p class="text-sm font-semibold text-blue">{program.skill.icon} {program.skill.name} · Grade {program.target_grade}</p>
				<h2 class="mt-3 text-2xl">{program.name}</h2>
				<p class="mt-3 text-navy/70">{program.description}</p>
				<p class="mt-5 text-sm font-semibold text-navy/45">{program.duration_days} days</p>
			</a>
		{/each}
	</div>
</section>
